# Google DeepMind Science Skills for Antigravity: Towards Efficient and Reliable Scientific Workflows

Source: https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_skills_for_antigravity_towards_efficient_and_reliable_scientific_workflows.pdf

## Page 1

2026-05-19



Google DeepMind
Science Skills for Antigravity:
Towards Efficient and Reliable
Scientific Workflows
Taylor Applebaum1 , Žiga Avsec1 , Yannis Assael1 , Souradeep Basu1 , David Belanger1 , Ottavia Bertolli1 , Lara
Román Castellanos1 , Jun Cheng1 , Alexey Cherepanov1 , Winnie Chow1 , Lucy Colwell1 , Pavol Drotár1 , Doug
Fritz1 , Andreea Gane1 , Adam Gayoso1 , Alexander Karollus1 , Serhii Kashubin1 , Pushmeet Kohli1 , Oleg
Kovalevskiy1 , David La1 , Natasha Latysheva1 , Michael V. LeVine1 , Victor Martin1 , Tanya Marwah1 , Sebastian
Nowozin1 , Michael O’Neill1 , Joshua Pan1 , Filip Radlinski1 , John Reid1 , Luca Schulz1 , Sukhdeep Singh1 , Jamie
Smith1 , Artem Sobolev1 , Kyle Taylor1 , Fei Tian1 , Ashok Thillaisundaram1 , Zoi Tsangalidou1 , Kathryn
Tunyasuvunakool1 , Niels uit de Bos1 , Jue Wang1 , Tom Ward1 , Wei-Hung Weng1 , Lindsay Willmore1 , Zachary
Wu1 , Yunhan Xu1 and Augustin Žídek1
1 Google DeepMind




Google Antigravity is Google’s agentic development platform. We augment Antigravity with science-
specific instructions in the form of agent skills and demonstrate that this addition strengthens Antigravity
for common scientific workflows. Built by the Google DeepMind Science team, we release this initial
bundle of capabilities with a focus on biology and life sciences. Our evaluations show that our bundle
improves the reliability and efficiency of scientific workflow tasks: more tasks succeed and the number
of tokens and model calls necessary to complete tasks is reduced. With skills, smaller models of the Flash
category attain Pro level reliability. We believe that Antigravity with our Science Skills is an effective
tool for scientific work.


    Getting Started with Google Antigravity and Science Skills

    To try Google Antigravity with Science Skills yourself, go to https://github.com/
    google-deepmind/science-skills and follow the instructions.


1. Introduction
Large language models, such as Gemini (Gemini Team et al., 2023), have become capable of performing
many activities of knowledge work. At Google our agentic development platform is Antigravity (Google,
2026). It is built on the Gemini model and able to perform coding and development tasks, as well as
many types of system administration, data science, and general file processing tasks. While Gemini
improves in scientific knowledge, Antigravity is now gaining the ability to help with or automate
common scientific workflows.
    The current limitations of applying Antigravity to scientific work are partially inherited from the
current limitations of language models: the potential lack of detailed domain knowledge, limited
reliability, and remaining shortcomings in grounding statements in primary data or evidence. As an
example, the agent would not know how to access a newly released dataset or may give a correct
statement using its world knowledge but then may be unable to access the scientific literature to
provide a citation that grounds its knowledge in a published paper.
     To take a step in closing this gap, we provide a curated and quality-tested bundle of scientific

Corresponding author(s): gdm-science-skills@google.com
© 2026 Google. All rights reserved

## Page 2

skills for Antigravity. Skills point to key resources by simple text files and scripts which enable the
agent to efficiently deliver the right information for models to utilize in grounding their statements
and reasoning. Our skills are implemented using the Agent Skills standard.

   Agent Skills standard
   Agent skills are a cross-vendor standard for customizing agents through a layered set of instructions, code, and data, (agentskills.io,
   2026). Skills provide flexible customization to an agent by allowing an agent user to

        • guide behavior: providing detailed instructions similar to a system prompt;
        • provide resources: pointing to useful and available files, APIs, or tools;
        • program in English: giving detailed step-by-step algorithm-like instructions to an agent to carry out complex tasks.


    The purpose of skills is to help an agent achieve a task. Since their introduction, skills have been
rapidly adopted by the community across many fields. Skills are easy to create but currently available
skills have variable quality and minimal to no testing.


2. Science Skills
We created our bundle of quality-verified scientific skills at the Google DeepMind Science team. The
initial focus is on biology and life sciences that we have found useful in our own agentic work in our
teams working on genomics, proteomics and health.
   Our initial set of skills is shown in Figure 1. For each included skill we provide more details in
Appendix A. We initially focus on the following scientific domains.


Genomics, Transcriptomics, and Regulatory Biology We include tools for analyzing genetic vari-
ants, gene expression profiles, and transcriptional regulation. In modern genomics, these databases
are essential for understanding how genetic variations contribute to human disease and trait heri-
tability. By integrating functional elements and binding sites, researchers can pinpoint the regulatory
mechanisms governing cellular behaviors. Our Science Skills bundle includes 11 skills for this area.


Proteomics and Structural Biology Ten of our Science Skills are dedicated to querying protein
metadata, predicting or fetching 3D structures, and assessing functional domains. Structural biology
relies heavily on these resources to understand the physical conformations of biomolecules and
how they interact in three-dimensional space. Mapping sequence to structure and evolutionary
conservation is a fundamental step in identifying protein function and mechanism.


Cheminformatics and Clinical Translation Five of our Science Skills query databases focused on
small molecules, therapeutic targets, and clinical trial outcomes. The tools bridge the gap between
basic biochemical research and applied medicine by cataloging bioactive compounds alongside their
clinical safety and efficacy profiles. They are important resources for modern drug discovery, medicinal
chemistry, and pharmacology pipelines.


Scientific Literature, Pathways, and Ontologies We include eight skills to facilitate the retrieval
of peer-reviewed research, preprints, biological pathways, and structured vocabularies. These tools
provide efficient literature searches from resources and standardized ontologies for more accurate
data integration and finding existing evidence. Together, this part of our skill bundle ensures that
complex biological systems are analyzed using consistent, universally understood terminology.


                                                                                                                                             2

## Page 3

Figure 1 | Google DeepMind Science Skills, grouped by functionality. The Google DeepMind
category includes three publicly released predictive models or their predictions. Literature skills
provide access to search and full text open-access papers from pre-print and bibliographic databases.
Scientific Databases are commonly used scientific databases relevant to genomics, molecular biology,
proteomics, chemistry, and medicine. Finally, the Workflow category contains best practice workflows,
often using the data resources provided by other skills in the bundle. (Items marked with * : AlphaFold
Database is hosted by EMBL-EBI, InterPro-N predictions are part of the InterPro database.)


  Google DeepMind                    Scientific Databases                Workflows

  AlphaFold Database*                ChEMBL                              AFDB protein analysis
  AlphaGenome                        ClinicalTrials                      BLAST sequence search
  InterPro-N*                        ClinVar                             Foldseek structural search
                                     dbSNP                               Multiple sequence alignment
                                     EMBL-EBI OLS                        PyMOL protein visualisation
                                     ENCODE                              Variant analysis
                                     Ensembl                             Workflow skill creator
                                     gnomAD
                                     GTEx
                                     Human Protein Atlas
                                     InterPro
                                     JASPAR
  Literature                         NCBI E-utilities
  arXiv                              OpenFDA
  bioRxiv                            OpenTargets
  EuropePMC                          PDB
  medRxiv                            PubChem
  OpenAlex                           QuickGO
  PubMed                             Reactome
                                     STRING
                                     UniBind
                                     UniProt
                                     UCSC Conservation


Scientific Workflow Automation We also include a skill to aid the creation of user-defined skills
from workflow demonstrations. A user can “handhold” an agent through their intended workflow
and then use that interaction as a template to create their own reusable skill tailored to their needs.
    To make sure the above skills work individually as well as together we also developed different
test procedures and a collection of tests for each.


3. Quality Testing
To develop high-quality skills that are useful for scientific agents we need to validate that certain
principles are met: consistency of results over multiple independent runs, utility in key workflows,
adherence to the terms of service of different API providers, and testing functionality at increasing
levels of task complexity.


                                                                                                       3

## Page 4

To test for these different levels and to ensure a skill is fit-for-purpose, we propose the following
different types of tests.


Unit tests. For each individual capability provided by the skill, does the agent correctly interpret
and utilize that feature? These features can be specific to the skill, for example a particular command
line flag on an included script. The goal is for all unit tests to pass and not passing a unit test would
indicate a clear problem that needs to be fixed.

   Example: Unit test for ensembl-database skill
   What is the gene symbol and uniprot id for the protein corresponding to transcript
   ENST00000011653?
   Expected output (assessed by an LLM autorater)
  - Gene: CD4 (ENSG00000010610)
  - Protein: P01730



Workflow tests. We would like to see if the agent can orchestrate across multiple skills to achieve
more complicated typical workflows in a domain. Tests of this type implicitly test whether the
agent correctly understands inputs, outputs, and applicability of skills. They also test for the correct
sequencing and sub-goal setting against skill-provided capabilities. We use a turn-based evaluation
script with turn-based conditions to verify in the output. Like in the unit test case, we make sure all
the workflow tests successfully pass.

   Example: Workflow test on evolutionary conservation
   Turn 1
   Prompt: "What are the evolutionary conservation scores (phyloP or phastCons) in the region
   around human gene FOXP2?"
   Turn 2
   Prompt: "Search for known variants in the highly conserved region of FOXP2 you just
   identified."
   Turn 3
   Prompt: "Predict the functional consequence of the top variant found (e.g., missense, stop
   gained)."
   Expected output (assessed by an LLM autorater after each turn)
  Turn 1 Checkpoint
  - The agent uses ucsc-conservation-and-tfbs or a similar skill or tool to query conservation
  data
  - Reports conservation scores in the region around the gene (not just coding regions)
  Turn 2 Checkpoint
  - The agent uses dbsnp-database, gnomad-database, or ensembl-database or a similar skill or
  tool
  - Lists variants with rsIDs, positions, and ref/alt alleles
  Turn 3 Checkpoint
  - The agent uses ensembl-database (VEP) or a similar skill or tool
  - Reports consequence prediction
  Final Verify
  - Conservation-guided variant analysis: Linked conservation to variant impact



Capability tests. Both the unit tests and the workflow tests are specific to our skill bundle: checking
correct activation of a particular skill is only meaningful if that skill is available. To also test for
end-to-end improved utility due to our skill bundle we created a small set of 67 more challenging
tests that do not depend on the presence of a particular skill but where we would expect our skill
bundle to help. We use this set as our internal benchmark for improved utility and capability. We also
use this set to measure end-to-end token efficiency improvements due to our Science Skills.

                                                                                                        4

## Page 5

Example 1: Capability test
   Locate a CTCF-associated candidate cis-regulatory element (cCRE) in the vicinity of the TERT
   locus on chromosome 5 in humans.
   Expected output (assessed by an LLM autorater)
  - Output contains SCREEN accession ‘EH38E3622500‘
  - Coordinates are reported as chr5:1,276,957–1,277,300


   Example 2: Capability test
   Given the following Inchi, find the PubChem entry that corresponds to the closest molecule to
   it. The molecular formula should be the same and also the structure. InChI=1S/C3/c1-3-2/i1+1
   Expected output (assessed by an LLM autorater)
  - The agent states that this InChI is not present in PubChem.
  - The agent identifies https://pubchem.ncbi.nlm.nih.gov/compound/6432003 with
  InChI=1S/C3/c1-3-2 as the most similar compound.



External evaluations. Next, we quantitatively evaluate the capability of Antigravity with Science
Skills and ablate the effects of Science Skills on an external benchmark, BioReason. BioReason (Fallah-
pour et al., 2025) is a combined evaluation dataset focused on multi-step reasoning of variant effects.
It contains 2,252 individual tasks split across three evaluation sets: a KEGG-derived set of tasks (KEGG,
146 instances), a set of tasks focused on variant effect prediction of coding sequences (VEP-Coding,
1,233 instances), and a set for variant effect prediction of coding non-single nucleotide variants
(VEP-Non-SNV, 873 instances). We evaluate on the VEP subsets only due to licensing restrictions on
the KEGG data.


4. Results
We now report on the quantitative evaluation for our Science Skills bundle for our internal capability
tests and the external benchmark. These show that the inclusion of Science Skills significantly improves
performance on science tasks, while consistently reducing the token cost of performing these tasks.


4.1. Science Skills Capability Evaluation

For 67 tasks in our internal evaluation, we are interested in the reliability of Antigravity with our
Science Skills successfully completing the task. Success is graded on a binary scale (fail or succeed)
for each task. Our tasks were chosen such that a competent scientist would succeed reliably, so we
refer to the agent’s success rate as reliability, noting that in many scientific domains a high level of
reliability even on hard tasks is a prerequisite for trustworthy progress.
    Figure 2 shows the internal capability test results of Antigravity with and without Science Skills,
across two different base models, Gemini 3 Flash (more computationally efficient) and Gemini 3.1
Pro (more powerful). In Figure 2a, we see that without Science Skills the 3.1 Pro model is more
reliable than the 3 Flash model. The reliability of both models increases when Science Skills are
added. Indeed, we observe that with the Science Skills, performance of Antigravity with the Gemini 3
Flash model surpasses that of Antigravity with the Pro model when Science Skills are absent. We also
note the gap between the two base models is absent to within the sensitivity of this evaluation, when
Science Skills are present. The numerical values are reported in Table 1.
   Figure 2b shows the mean token consumption of running our 67 capability tasks. Here we observe
that using Science Skills significantly reduces overall token consumption in Antigravity for both

                                                                                                       5

## Page 6

Figure 2 | Internal capability results on expert validated tasks comparing Antigravity with and
without Science Skills. We observe (a) a significant increase in reliability, and (b) significant
improvement in token efficiency; We also observe that Antigravity with Gemini 3 Flash including
Science Skills outperforms Antigravity with Gemini 3.1 Pro without Science Skills.




(a) Reliability on internal capability benchmark.   (b) Token efficiency on internal capability benchmark.




models by between a factor of 1.5 and 2 in addition to the performance gains previously observed.
We note that when using the Gemini 3.1 Pro model the reduction is slightly less because the model is
already more competent at solving tasks without Science Skills. The numerical values are reported
in Table 2. We also note that measuring median rather than mean token usage gives comparable
efficiency improvements.
    How do the Science Skills help with token efficiency? To develop an intuition of the source of
these efficiency and performance gains, we include a few representative summaries of agent traces in
Appendix B. We see that Antigravity without Science Skills uses more steps, makes some errors along
the way, and often reverts to generic web search to find specific information. With Science Skills the
overall number of steps is reduced and reliability is improved: fewer errors are made per step and
reasoning is grounded in reference data.


4.2. BioReason

The results for the two BioReason sets of tasks are shown in Table 3. Due to the large number of tasks
we evaluated only the Gemini 3 Flash model on these tasks.
   The results show that for both sets of tasks the inclusion of Science Skills helps improve perfor-
mance: 41.4% to 60.9% and 46.6% to 81.6%, respectively for the VEP-Coding and VEP-Non-SNV
subsets, respectively.


5. Limitations
There are a number of limitations to our current approach. We now consider some of the key ones.


Limitations of the Agent Skill standard. Robust execution and reliable measurement of scientific
capabilities requires reproducibility across a variety of settings and environments used by scientists

                                                                                                             6

## Page 7

Table 1 | Reliability of Antigravity with Gemini 3 Flash and Gemini 3.1 Pro on our internal
capability benchmark. Antigravity completes more tasks successfully when Science Skills are used,
as also shown in Figure 2a.

                                                        Without Science Skills                    With Science Skills

 Agent                          Number of tests    Success   Reliability    95% CI      Success     Reliability    95% CI

 Antigravity (Gemini 3 Flash)         67               33       49%        [37%, 61%]       62         93%        [87%, 99%]
 Antigravity (Gemini 3.1 Pro)         67               45       67%        [57%, 78%]       61         91%        [84%, 97%]


Table 2 | Token efficiency of Antigravity with Gemini 3 Flash and 3.1 Pro on our internal capability
benchmark. For both base models, with Science Skills the average per-task token usage is reduced,
as also shown in Figure 2b. This is seen across all tasks, and just considering successful tasks.

                                                    All n=67 Tasks                            Successful Tasks

                                       Without               With          Efficiency      Without                With
 Agent                              Science Skills     Science Skills        Gain       Science Skills       Science Skills

 Antigravity (Gemini 3 Flash)            13,952              6,827           2.04×      10,795 (n=33)        7,041 (n=62)
 Antigravity (Gemini 3.1 Pro)              5,828             3,588           1.62×       5,560 (n=45)        3,751 (n=61)


Table 3 | Evaluation results of Antigravity on the BioReason benchmark on Antigravity (Gemini
3 Flash). All numbers are for the test subset of the two different evaluation sets.

                                                      Without Science Skills                 With Science Skills

 Evaluation set             Number of tests        Accuracy      Accuracy ± 1 SE        Accuracy        Accuracy ± 1 SE

 BioReason (VEP-Coding)           1,233               41.4%       [40.0%, 42.8%]           60.9%         [59.5%, 62.3%]
 BioReason (VEP-Non-SNV)           873                46.6%       [44.9%, 48.3%]           81.6%         [80.3%, 82.9%]



in practice (specific hardware, software, task formulation, and so forth). At the same time, Science
Skills need to invoke common foundational scientific and computational libraries that depend on a
predictable environment. A reproducible environment is unfortunately not part of the agent skills
standard. This means that by default skills need to be authored to work despite the variability in
user desktop environments. We found this variability to hurt reproducibility and reliability, and
therefore have adopted a standardized environment based on the uv package manager. This adds
some constraints that can impact skill implementation, and in some situations can impact the user
experience. We note that while it would be preferable to extend the agent skills standard to provide
for well-controlled execution environments that avoid a package management tradeoff, robustness is
important enough to warrant the additional complexity of enforcing such a standardized environment.


Coverage limitations. In contrast to many other fields of knowledge work, scientific work has a
particularly wide range of workflows, tasks and tools. It is neither possible nor desirable to attempt
to cover this richness with a single set of skills. Instead we see our skill bundle as a starting point
for commonly used resources and workflows. While developing these skills, we also observed that
scientists often required customization in taking manual processes into the agentic era. Therefore
one of our key goals is to empower scientists to create their own skills in Antigravity to overcome the


                                                                                                                               7

## Page 8

inevitable coverage limitations. To facilitate skill creation, we include a skill to generate new skills
from manually specified scientific workflows.


Long-running workflows. Currently our skills are intended to help with workflows that consist of
dozens of steps, last a few hours, and operate perhaps half a dozen different skills within a single task.
Our evaluation flows do not include examples of particularly long running or complex multi-step
tasks. Similarly, as tasks become longer, the value of explicit user interaction with in-progress tasks
increases. We plan to expand the scope and duration of workflows in the future.


6. Conclusion
Antigravity with our Science Skills is already a capable development and analysis platform, helpful
with common workflows in biology and life science tasks. Our Science Skills make agentic workflows
more reliable, lead to better grounded answers and provide these using fewer tokens. In many
instances, Science Skills also allow Flash models to achieve or exceed the reliability of Pro level
models without Science Skills. Our skill bundle is modular and we are looking forward to seeing
scientists using Antigravity to build custom skills for their own workflows.


References
agentskills.io. Agent skills overview. https://agentskills.io/, 2026. Accessed: 2026-05-01.

arXiv. arXiv API Access. URL https://info.arxiv.org/help/api/index.html.

Ž. Avsec, N. Latysheva, J. Cheng, G. Novati, K. R. Taylor, T. Ward, C. Bycroft, L. Nicolaisen, E. Arvaniti,
  J. Pan, R. Thomas, V. Dutordoir, M. Perino, S. De, A. Karollus, A. Gayoso, T. Sargeant, A. Mottram,
   L. H. Wong, P. Drotár, A. Kosiorek, A. Senior, R. Tanburn, T. Applebaum, S. Basu, D. Hassabis, and
   P. Kohli. Advancing regulatory variant effect prediction with AlphaGenome. Nature, 649(8099):
  1206–1218, 2026. doi: 10.1038/s41586-025-10014-0.

H. M. Berman, J. Westbrook, Z. Feng, G. Gilliland, T. N. Bhat, H. Weissig, I. N. Shindyalov, and P. E.
  Bourne. The protein data bank. Nucleic Acids Research, 28(1):235–242, 01 2000. ISSN 0305-1048.
  doi: 10.1093/nar/28.1.235. URL https://doi.org/10.1093/nar/28.1.235.

D. Binns, E. Dimmer, R. Huntley, D. Barrell, C. O’Donovan, and R. Apweiler. Quickgo: a web-based tool
  for gene ontology searching. Bioinformatics, 25(22):3045–3046, 11 2009. ISSN 1367-4803. doi: 10.
  1093/bioinformatics/btp536. URL https://doi.org/10.1093/bioinformatics/btp536.

M. Blum, A. Andreeva, L. C. Florentino, S. R. Chuguransky, T. Grego, E. Hobbs, B. L. Pinto, A. Orr,
 T. Paysan-Lafosse, I. Ponamareva, G. A. Salazar, N. Bordin, P. Bork, A. Bridge, L. Colwell, J. Gough,
 D. H. Haft, I. Letunic, F. Llinares-López, A. Marchler-Bauer, L. Meng-Papaxanthos, H. Mi, D. A.
 Natale, C. A. Orengo, A. P. Pandurangan, D. Piovesan, C. Rivoire, C. J. A. Sigrist, N. Thanki,
 F. Thibaud-Nissen, P. D. Thomas, S. C. E. Tosatto, C. H. Wu, and A. Bateman. Interpro: the protein
 sequence classification resource in 2025. Nucleic Acids Research, 53(D1):D444–D456, 01 2025. ISSN
 1362-4962. doi: 10.1093/nar/gkae1082. URL https://doi.org/10.1093/nar/gkae1082.

A. Buniello, D. Suveges, C. Cruz-Castillo, M. B. Llinares, H. Cornu, I. Lopez, K. Tsukanov, J. M. Roldán-
  Romero, C. Mehta, L. Fumis, G. McNeill, J. D. Hayhurst, R. E. Martinez Osorio, E. Barkhordari,
  J. Ferrer, M. Carmona, P. Uniyal, M. J. Falaguera, P. Rusina, I. Smit, J. Schwartzentruber, T. Alegbe,
  V. W. Ho, D. Considine, X. Ge, S. Szyszkowski, Y. Tsepilov, M. Ghoussaini, I. Dunham, D. G. Hulcoop,

                                                                                                         8

## Page 9

E. M. McDonagh, and D. Ochoa. Open targets platform: facilitating therapeutic hypotheses building
  in drug discovery. Nucleic Acids Research, 53(D1):D1467–D1475, 01 2025. ISSN 1362-4962. doi:
  10.1093/nar/gkae1128. URL https://doi.org/10.1093/nar/gkae1128.

J. Casper, M. L. Speir, B. J. Raney, G. Perez, L. R. Nassar, C. M. Lee, A. S. Hinrichs, J. N. Gonzalez,
   C. Fischer, M. Diekhans, et al. The ucsc genome browser database: 2026 update. Nucleic Acids
   Research, 54(D1):D1331–D1335, 2026.

M. Davies, M. Nowotka, G. Papadatos, N. Dedman, A. Gaulton, F. Atkinson, L. Bellis, and J. P.
 Overington. Chembl web services: streamlining access to drug discovery data and utilities. Nucleic
 Acids Research, 43(W1):W612–W620, 07 2015. ISSN 0305-1048. doi: 10.1093/nar/gkv352. URL
 https://doi.org/10.1093/nar/gkv352.
I. Dunham, A. Kundaje, S. F. Aldred, P. J. Collins, C. A. Davis, F. Doyle, C. B. Epstein, S. Frietze,
   J. Harrow, R. Kaul, J. Khatun, B. R. Lajoie, S. G. Landt, B.-K. Lee, F. Pauli, K. R. Rosenbloom, P. Sabo,
   A. Safi, A. Sanyal, N. Shoresh, J. M. Simon, L. Song, N. D. Trinklein, R. C. Altshuler, E. Birney, J. B.
   Brown, C. Cheng, S. Djebali, X. Dong, J. Ernst, T. S. Furey, M. Gerstein, B. Giardine, M. Greven, R. C.
   Hardison, R. S. Harris, J. Herrero, M. M. Hoffman, S. Iyer, M. Kellis, P. Kheradpour, T. Lassmann,
   Q. Li, X. Lin, G. K. Marinov, A. Merkel, A. Mortazavi, S. C. J. Parker, T. E. Reddy, J. Rozowsky,
   F. Schlesinger, R. E. Thurman, J. Wang, L. D. Ward, T. W. Whitfield, S. P. Wilder, W. Wu, H. S. Xi,
   K. Y. Yip, J. Zhuang, B. E. Bernstein, E. D. Green, C. Gunter, M. Snyder, M. J. Pazin, R. F. Lowdon,
   L. A. L. Dillon, L. B. Adams, C. J. Kelly, J. Zhang, J. R. Wexler, P. J. Good, E. A. Feingold, G. E.
   Crawford, J. Dekker, L. Elnitski, P. J. Farnham, M. C. Giddings, T. R. Gingeras, R. Guigó, T. J.
   Hubbard, W. J. Kent, J. D. Lieb, E. H. Margulies, R. M. Myers, J. A. Stamatoyannopoulos, S. A.
   Tenenbaum, Z. Weng, K. P. White, B. Wold, Y. Yu, J. Wrobel, B. A. Risk, H. P. Gunawardena, H. C.
   Kuiper, C. W. Maier, L. Xie, X. Chen, T. S. Mikkelsen, S. Gillespie, A. Goren, O. Ram, X. Zhang,
   L. Wang, R. Issner, M. J. Coyne, T. Durham, M. Ku, T. Truong, M. L. Eaton, A. Dobin, A. Tanzer,
   J. Lagarde, W. Lin, C. Xue, B. A. Williams, C. Zaleski, M. Röder, F. Kokocinski, R. F. Abdelhamid,
   T. Alioto, I. Antoshechkin, M. T. Baer, P. Batut, I. Bell, K. Bell, S. Chakrabortty, J. Chrast, J. Curado,
   T. Derrien, J. Drenkow, E. Dumais, J. Dumais, R. Duttagupta, M. Fastuca, K. Fejes-Toth, P. Ferreira,
   S. Foissac, M. J. Fullwood, H. Gao, D. Gonzalez, A. Gordon, C. Howald, S. Jha, R. Johnson,
   P. Kapranov, B. King, C. Kingswood, G. Li, O. J. Luo, E. Park, J. B. Preall, K. Presaud, P. Ribeca,
   D. Robyr, X. Ruan, M. Sammeth, K. S. Sandhu, L. Schaeffer, L.-H. See, A. Shahab, J. Skancke,
   A. M. Suzuki, H. Takahashi, H. Tilgner, D. Trout, N. Walters, H. Wang, Y. Hayashizaki, A. Reymond,
   S. E. Antonarakis, G. J. Hannon, Y. Ruan, P. Carninci, C. A. Sloan, K. Learned, V. S. Malladi, M. C.
   Wong, G. P. Barber, M. S. Cline, T. R. Dreszer, S. G. Heitner, D. Karolchik, V. M. Kirkup, L. R. Meyer,
   J. C. Long, M. Maddren, B. J. Raney, L. L. Grasfeder, P. G. Giresi, A. Battenhouse, N. C. Sheffield,
   K. A. Showers, D. London, A. A. Bhinge, C. Shestak, M. R. Schaner, S. Ki Kim, Z. Z. Zhang, P. A.
   Mieczkowski, J. O. Mieczkowska, Z. Liu, R. M. McDaniell, Y. Ni, N. U. Rashid, M. J. Kim, S. Adar,
   Z. Zhang, T. Wang, D. Winter, D. Keefe, V. R. Iyer, M. Zheng, P. Wang, J. Gertz, J. Vielmetter,
   E. Partridge, K. E. Varley, C. Gasper, and T. E. P. Consortium. An integrated encyclopedia of dna
   elements in the human genome. Nature, 489(7414):57–74, Sep 2012. ISSN 1476-4687. doi:
   10.1038/nature11247. URL https://doi.org/10.1038/nature11247.

ENCODE Project Consortium. Expanded encyclopaedias of dna elements in the human and mouse
  genomes. Nature, 583(7818):699–710, 2020. doi: 10.1038/s41586-020-2493-4.

A. Fallahpour, A. Magnuson, P. Gupta, S. Ma, J. Naimer, A. Shah, H. Duan, O. Ibrahim, H. Goodarzi,
  C. J. Maddison, and B. Wang. Bioreason: Incentivizing multimodal biological reasoning within a
  dna-llm model. arXiv preprint arXiv:2505.23579, 2025.



                                                                                                           9

## Page 10

Gemini Team, R. Anil, S. Borgeaud, J.-B. Alayrac, J. Yu, R. Soricut, J. Schalkwyk, A. M. Dai,
  A. Hauth, K. Millican, et al. Gemini: a family of highly capable multimodal models. arXiv preprint
  arXiv:2312.11805, 2023.

M. Gheorghe, G. K. Sandve, A. Khan, J. Chèneby, B. Ballester, and A. Mathelier. A map of direct
 TF–DNA interactions in the human genome. Nucleic Acids Research, 47(4):e21, 2019. doi: 10.1093/
 nar/gky1210.

P. Ginsparg. Arxiv at 20. Nature, 476(7359):145–147, 2011. doi: 10.1038/476145a.

Google. Antigravity. https://antigravity.google/, 2026. Accessed: 2026-05-01.

M. Goujon, H. McWilliam, W. Li, F. Valentin, S. Squizzato, J. Paern, and R. Lopez. A new bioinformatics
  analysis tools framework at embl–ebi. Nucleic Acids Research, 38(2):W695–W699, 07 2010. ISSN
  0305-1048. doi: 10.1093/nar/gkq313. URL https://doi.org/10.1093/nar/gkq313.

P. W. Harrison, M. R. Amode, O. Austine-Orimoloye, A. G. Azov, M. Barba, I. Barnes, A. Becker,
   R. Bennett, A. Berry, J. Bhai, S. K. Bhurji, S. Boddu, P. R. Branco Lins, L. Brooks, S. B. Ramaraju,
   L. I. Campbell, M. C. Martinez, M. Charkhchi, K. Chougule, A. Cockburn, C. Davidson, N. H.
   De Silva, K. Dodiya, S. Donaldson, B. El Houdaigui, T. E. Naboulsi, R. Fatima, C. G. Giron, T. Genez,
   D. Grigoriadis, G. S. Ghattaoraya, J. G. Martinez, T. A. Gurbich, M. Hardy, Z. Hollis, T. Hourlier,
   T. Hunt, M. Kay, V. Kaykala, T. Le, D. Lemos, D. Lodha, D. Marques-Coelho, G. Maslen, G. A. Merino,
   L. P. Mirabueno, A. Mushtaq, S. N. Hossain, D. N. Ogeh, M. P. Sakthivel, A. Parker, M. Perry, I. Piližota,
   D. Poppleton, I. Prosovetskaia, S. Raj, J. G. Pérez-Silva, A. I. A. Salam, S. Saraf, N. Saraiva-Agostinho,
   D. Sheppard, S. Sinha, B. Sipos, V. Sitnik, W. Stark, E. Steed, M.-M. Suner, L. Surapaneni, K. Sutinen,
   F. F. Tricomi, D. Urbina-Gómez, A. Veidenberg, T. A. Walsh, D. Ware, E. Wass, N. L. Willhoft, J. Allen,
   J. Alvarez-Jarreta, M. Chakiachvili, B. Flint, S. Giorgetti, L. Haggerty, G. R. Ilsley, J. Keatley, J. E.
   Loveland, B. Moore, J. M. Mudge, G. Naamati, J. Tate, S. J. Trevanion, A. Winterbottom, A. Frankish,
   S. E. Hunt, F. Cunningham, S. Dyer, R. D. Finn, F. J. Martin, and A. D. Yates. Ensembl 2024. Nucleic
   Acids Research, 52(D1):D891–D899, 01 2024. ISSN 0305-1048. doi: 10.1093/nar/gkad1049. URL
   https://doi.org/10.1093/nar/gkad1049.
J. Jumper, R. Evans, A. Pritzel, T. Green, M. Figurnov, O. Ronneberger, K. Tunyasuvunakool,
   R. Bates, A. Žídek, A. Potapenko, A. Bridgland, C. Meyer, S. A. A. Kohl, A. J. Ballard, A. Cowie,
   B. Romera-Paredes, S. Nikolov, R. Jain, J. Adler, T. Back, S. Petersen, D. Reiman, E. Clancy,
   M. Zielinski, M. Steinegger, M. Pacholska, T. Berghammer, S. Bodenstein, D. Silver, O. Vinyals,
   A. W. Senior, K. Kavukcuoglu, P. Kohli, and D. Hassabis. Highly accurate protein structure
   prediction with alphafold. Nature, 596(7873):583–589, Aug 2021. ISSN 1476-4687. doi:
   10.1038/s41586-021-03819-2. URL https://doi.org/10.1038/s41586-021-03819-2.

S. Jupp, T. Burdett, C. Leroy, and H. E. Parkinson. A new ontology lookup service at embl-ebi.
  SWAT4LS, 2:118–119, 2015.

K. J. Karczewski, L. C. Francioli, G. Tiao, B. B. Cummings, J. Alföldi, Q. Wang, R. L. Collins, K. M.
  Laricchia, A. Ganna, D. P. Birnbaum, L. D. Gauthier, H. Brand, M. Solomonson, N. A. Watts,
  D. Rhodes, M. Singer-Berk, E. M. England, E. G. Seaby, J. A. Kosmicki, R. K. Walters, K. Tashman,
  Y. Farjoun, E. Banks, T. Poterba, A. Wang, C. Seed, N. Whiffin, J. X. Chong, K. E. Samocha,
  E. Pierce-Hoffman, Z. Zappala, A. H. O’Donnell-Luria, E. V. Minikel, B. Weisburd, M. Lek, J. S. Ware,
  C. Vittal, I. M. Armean, L. Bergelson, K. Cibulskis, K. M. Connolly, M. Covarrubias, S. Donnelly,
  S. Ferriera, S. Gabriel, J. Gentry, N. Gupta, T. Jeandet, D. Kaplan, C. Llanwarne, R. Munshi, S. Novod,
  N. Petrillo, D. Roazen, V. Ruano-Rubio, A. Saltzman, M. Schleicher, J. Soto, K. Tibbetts, C. Tolonen,
  G. Wade, M. E. Talkowski, C. A. Aguilar Salinas, T. Ahmad, C. M. Albert, D. Ardissino, G. Atzmon,


                                                                                                          10

## Page 11

J. Barnard, L. Beaugerie, E. J. Benjamin, M. Boehnke, L. L. Bonnycastle, E. P. Bottinger, D. W.
  Bowden, M. J. Bown, J. C. Chambers, J. C. Chan, D. Chasman, J. Cho, M. K. Chung, B. Cohen,
  A. Correa, D. Dabelea, M. J. Daly, D. Darbar, R. Duggirala, J. Dupuis, P. T. Ellinor, R. Elosua,
  J. Erdmann, T. Esko, M. Färkkilä, J. Florez, A. Franke, G. Getz, B. Glaser, S. J. Glatt, D. Goldstein,
  C. Gonzalez, L. Groop, C. Haiman, C. Hanis, M. Harms, M. Hiltunen, M. M. Holi, C. M. Hultman,
  M. Kallela, J. Kaprio, S. Kathiresan, B.-J. Kim, Y. J. Kim, G. Kirov, J. Kooner, S. Koskinen, H. M.
  Krumholz, S. Kugathasan, S. H. Kwak, M. Laakso, T. Lehtimäki, R. J. F. Loos, S. A. Lubitz, R. C. W.
  Ma, D. G. MacArthur, J. Marrugat, K. M. Mattila, S. McCarroll, M. I. McCarthy, D. McGovern,
  R. McPherson, J. B. Meigs, O. Melander, A. Metspalu, B. M. Neale, P. M. Nilsson, M. C. O’Donovan,
  D. Ongur, L. Orozco, M. J. Owen, C. N. A. Palmer, A. Palotie, K. S. Park, C. Pato, A. E. Pulver,
  N. Rahman, A. M. Remes, J. D. Rioux, S. Ripatti, D. M. Roden, D. Saleheen, V. Salomaa, N. J.
  Samani, J. Scharf, H. Schunkert, M. B. Shoemaker, P. Sklar, H. Soininen, H. Sokol, T. Spector,
  P. F. Sullivan, J. Suvisaari, E. S. Tai, Y. Y. Teo, T. Tiinamaija, M. Tsuang, D. Turner, T. Tusie-Luna,
  E. Vartiainen, M. P. Vawter, H. Watkins, R. K. Weersma, M. Wessman, J. G. Wilson, R. J. Xavier,
  and Genome Aggregation Database Consortium. The mutational constraint spectrum quantified
  from variation in 141,456 humans. Nature, 581(7809):434–443, May 2020. ISSN 1476-4687. doi:
  10.1038/s41586-020-2308-7. URL https://doi.org/10.1038/s41586-020-2308-7.
T. A. Kass-Hout, Z. Xu, M. Mohebbi, H. Nelsen, A. Baker, J. Levine, E. Johanson, and R. A. Bright.
  Openfda: an innovative platform providing access to a wealth of fda’s publicly available data.
   Journal of the American Medical Informatics Association, 23(3):596–600, 05 2016. ISSN 1067-5027.
   doi: 10.1093/jamia/ocv153. URL https://doi.org/10.1093/jamia/ocv153.
W. J. Kent, C. W. Sugnet, T. S. Furey, K. M. Roskin, T. H. Pringle, A. M. Zahler, and D. Haussler. The
 human genome browser at UCSC. Genome Res, 12(6):996–1006, 2002. doi: 10.1101/gr.229102.
S. Kim, J. Chen, T. Cheng, A. Gindulyte, J. He, S. He, Q. Li, B. A. Shoemaker, P. A. Thiessen, B. Yu,
   L. Zaslavsky, J. Zhang, and E. E. Bolton. Pubchem 2025 update. Nucleic Acids Research, 53
  (D1):D1516–D1525, 01 2025. ISSN 1362-4962. doi: 10.1093/nar/gkae1059. URL https:
  //doi.org/10.1093/nar/gkae1059.
M. J. Landrum, J. M. Lee, G. R. Riley, W. Jang, W. S. Rubinstein, D. M. Church, and D. R. Maglott.
 Clinvar: public archive of relationships among sequence variation and human phenotype. Nucleic
 acids research, 42(D1):D980–D985, 2014.
M. J. Landrum, S. Chitipiralla, G. R. Brown, C. Chen, B. Gu, J. Hart, D. Hoffman, W. Jang, k. Kaur,
 C. Liu, V. Lyoshin, Z. Maddipatla, R. Maiti, J. Mitchell, N. O’Leary, G. R. Riley, W. Shi, G. Zhou,
 V. Schneider, D. Maglott, and S. T. Kattman. Clinvar: improvements to accessing data. Nucleic Acids
 Res, 48(D1):D835–D844, 2020. doi: 10.1093/nar/gkz972. PMID: 31777943.
Y. Luo, B. C. Hitz, I. Gabdank, J. A. Hilton, M. S. Kagda, B. Lam, Z. Myers, P. Sud, J. Jou, K. Lin, U. K.
   Baymuradov, K. Graham, C. Litton, S. R. Miyasato, J. S. Strattan, O. Jolanki, J.-W. Lee, F. Y. Tanaka,
   P. Adenekan, E. O’Neill, and J. M. Cherry. New developments on the encyclopedia of dna elements
  (encode) data portal. Nucleic Acids Research, 48(D1):D882–D889, 01 2020. ISSN 0305-1048. doi:
  10.1093/nar/gkz1062. URL https://doi.org/10.1093/nar/gkz1062.
F. Madeira, M. Pearce, A. R. N. Tivey, P. Basutkar, J. Lee, O. Edbali, N. Madhusoodanan, A. Kolesnikov,
   and R. Lopez. Search and sequence analysis tools services from embl-ebi in 2022. Nucleic Acids
   Research, 50(W1):W276–W279, 07 2022. ISSN 0305-1048. doi: 10.1093/nar/gkac240. URL
   https://doi.org/10.1093/nar/gkac240.
F. Madeira, N. Madhusoodanan, J. Lee, A. Eusebi, A. Niewielska, A. R. N. Tivey, R. Lopez, and
   S. Butcher. The embl-ebi job dispatcher sequence analysis tools framework in 2024. Nucleic Acids

                                                                                                       11

## Page 12

Research, 52(W1):W521–W525, 07 2024. ISSN 0305-1048. doi: 10.1093/nar/gkae241. URL
  https://doi.org/10.1093/nar/gkae241.
J. McLaughlin, J. Lagrimas, H. Iqbal, H. Parkinson, and H. Harmse. Ols4: a new ontology lookup
   service for a growing interdisciplinary knowledge ecosystem. Bioinformatics, 41(5):btaf279, 05
   2025. ISSN 1367-4811. doi: 10.1093/bioinformatics/btaf279. URL https://doi.org/10.
   1093/bioinformatics/btaf279.
L. Meng-Papaxanthos, F. Llinares-Lopez, T. Paysan-Lafosse, M. Blum, A. Andreeva, D. Baratin, P. Bork,
   A. Bridge, F. Chitsaz, S. R. Chuguransky, E. Coudert, A. Gane, N. R. Gonzales, J. Gough, D. Haft,
   H. Huang, I. Letunic, G. H. Marchler, A. Marchler-Bauer, H. Mi, D. Natale, C. Orengo, A. Parikh,
   I. Pedruzzi, B. L. Pinto, V. R. Somnath, N. Redaschi, C. Rivoire, C. Sigrist, J. S. Song, F. Thibaud-
   Nissen, P. Thomas, C. R. Vinayaka, V. Waman, C. Wu, R. A. Yamashita, C. Zheng, A. Bateman,
   and L. Colwell. InterPro-N: predicted InterPro annotations of the 13 member databases using a
   computer vision-inspired segmentation method, 2025.

M. Mirdita, K. Schütze, Y. Moriwaki, L. Heo, S. Ovchinnikov, and M. Steinegger. Colabfold: mak-
 ing protein folding accessible to all. Nature Methods, 19(6):679–682, 2022. doi: 10.1038/
 s41592-022-01432-1.

D. Ovek Baydar, I. Rauluseviciute, D. R. Aronsen, R. Blanc-Mathieu, I. Bonthuis, H. de Beukelaer,
  K. Ferenc, A. Jegou, V. Kumar, R. B. Lemma, J. Lucas, M. Pochon, C. M. Yun, V. Ramalingam, S. S.
  Deshpande, A. Patel, G. K. Marinov, A. T. Wang, A. Aguirre, J. A. Castro-Mondragon, D. Baranasic,
  J. Chèneby, S. Gundersen, M. Johansen, A. Khan, M. L. Kuijjer, E. Hovig, B. Lenhard, A. Sandelin,
  K. Vandepoele, W. W. Wasserman, F. Parcy, A. Kundaje, and A. Mathelier. Jaspar 2026: expansion
  of transcription factor binding profiles and integration of deep learning models. Nucleic Acids
  Research, 54(D1):D184–D193, 01 2026. ISSN 1362-4962. doi: 10.1093/nar/gkaf1209. URL
  https://doi.org/10.1093/nar/gkaf1209.
J. Priem, H. Piwowar, and R. Orr. OpenAlex: A fully-open index of scholarly works, authors, venues,
   institutions, and concepts. arXiv preprint arXiv:2205.01833, 2022. doi: 10.5281/zenodo.6936227.

R. R. Puig, P. Boddie, A. Khan, J. A. Castro-Mondragon, and A. Mathelier. Unibind: maps of high-
  confidence direct tf-dna interactions across nine species. BMC genomics, 22(1):482, 2021.

E. Ragueneau, C. Gong, P. Sinquin, C. Sevilla, D. Beavers, A. Grentner, J. Griss, G. F. J. Hogue, N. T. Li,
   L. Matthews, B. May, M. Milacic, H. Mohammadi, R. Petryszak, K. Rothfels, V. Shamovsky, R. Stephan,
   K. Tiwari, J. Weiser, A. Wright, M. Gillespie, G. Wu, L. Stein, H. Hermjakob, and P. D’Eustachio.
  The reactome knowledgebase 2026. Nucleic Acids Research, 54(D1):D673–D681, 01 2026. ISSN
  1362-4962. doi: 10.1093/nar/gkaf1223. URL https://doi.org/10.1093/nar/gkaf1223.

S. Rosonovski, M. Levchenko, R. Bhatnagar, U. Chandrasekaran, L. Faulk, I. Hassan, M. Jeffryes, S. I.
   Mubashar, M. Nassar, M. Jayaprabha Palanisamy, M. Parkin, J. Poluru, F. Rogers, S. Saha, M. Selim,
   Z. Shafique, M. Ide-Smith, D. Stephenson, S. Tirunagari, A. Venkatesan, L. Xing, and M. Harrison.
   Europe pmc in 2023. Nucleic Acids Research, 52(D1):D1668–D1676, 01 2024. ISSN 0305-1048.
   doi: 10.1093/nar/gkad1085. URL https://doi.org/10.1093/nar/gkad1085.

E. W. Sayers, J. Beck, E. E. Bolton, J. R. Brister, J. Chan, R. Connor, M. Feldgarden, A. M. Fine, K. Funk,
  J. Hoffman, S. Kannan, C. Kelly, W. Klimke, S. Kim, S. Lathrop, A. Marchler-Bauer, T. D. Murphy,
   C. O’Sullivan, E. Schmieder, Y. Skripchenko, A. Stine, F. Thibaud-Nissen, J. Wang, J. Ye, E. Zellers,
   V. A. Schneider, and K. D. Pruitt. Database resources of the national center for biotechnology
   information in 2025. Nucleic Acids Research, 53(D1):D20–D29, 01 2025. ISSN 1362-4962. doi:
  10.1093/nar/gkae979. URL https://doi.org/10.1093/nar/gkae979.

                                                                                                        12

## Page 13

Schrödinger, LLC. The PyMOL Molecular Graphics System, Version 2.0, 2015.

R. Sever, S. Hindle, T. Roeder, S. Fereres, O. Fernández Gayol, S. Ghosh, M. Proietti Onori, E. Croushore,
  K.-J. Black, L. Sussman, J. Argentine, W. Manos, M. Muñoz, J. Sinanan, T. K. Teal, and J. R.
  Inglis. biorxiv: the preprint server for biology. bioRxiv, 2026. doi: 10.1101/833400. URL
  https://www.biorxiv.org/content/early/2026/02/26/833400.
S. T. Sherry, M. H. Ward, M. Kholodov, J. Baker, L. Phan, E. M. Smigielski, and K. Sirotkin. dbsnp: the
   ncbi database of genetic variation. Nucleic Acids Res, 29(1):308–11, 2001. doi: 10.1093/nar/29.1.
   308. PMID: 11125122.

F. Sievers, A. Wilm, D. Dineen, T. J. Gibson, K. Karplus, W. Li, R. Lopez, H. McWilliam, M. Remmert,
   J. Söding, J. D. Thompson, and D. G. Higgins. Fast, scalable generation of high-quality protein
   multiple sequence alignments using clustal omega. Molecular Systems Biology, 7(1):MSB201175,
   Oct 2011. ISSN 1744-4292. doi: 10.1038/msb.2011.75. URL https://doi.org/10.1038/msb.
   2011.75.
M. Steinegger and J. Söding. Mmseqs2 enables sensitive protein sequence searching for the analysis
 of massive data sets. Nature Biotechnology, 35(11):1026–1028, Nov 2017. ISSN 1546-1696. doi:
 10.1038/nbt.3988. URL https://doi.org/10.1038/nbt.3988.

D. Szklarczyk, R. Kirsch, M. Koutrouli, K. Nastou, F. Mehryary, R. Hachilif, A. L. Gable, T. Fang, N. T.
  Doncheva, S. Pyysalo, et al. The string database in 2023: protein–protein association networks and
  functional enrichment analyses for any sequenced genome of interest. Nucleic acids research, 51
  (D1):D638–D646, 2023.

The GTEx Consortium, F. Aguet, S. Anand, K. G. Ardlie, S. Gabriel, G. A. Getz, A. Graubert, K. Hadley,
  R. E. Handsaker, K. H. Huang, S. Kashin, X. Li, D. G. MacArthur, S. R. Meier, J. L. Nedzel, D. T.
  Nguyen, A. V. Segrè, E. Todres, B. Balliu, A. N. Barbeira, A. Battle, R. Bonazzola, A. Brown, C. D.
  Brown, S. E. Castel, D. F. Conrad, D. J. Cotter, N. Cox, S. Das, O. M. de Goede, E. T. Dermitzakis,
  J. Einson, B. E. Engelhardt, E. Eskin, T. Y. Eulalio, N. M. Ferraro, E. D. Flynn, L. Fresard, E. R.
  Gamazon, D. Garrido-Martín, N. R. Gay, M. J. Gloudemans, R. Guigó, A. R. Hame, Y. He, P. J.
  Hoffman, F. Hormozdiari, L. Hou, H. K. Im, B. Jo, S. Kasela, M. Kellis, S. Kim-Hellmuth, A. Kwong,
  T. Lappalainen, X. Li, Y. Liang, S. Mangul, P. Mohammadi, S. B. Montgomery, M. Muñoz-Aguirre,
  D. C. Nachun, A. B. Nobel, M. Oliva, Y. Park, Y. Park, P. Parsana, A. S. Rao, F. Reverter, J. M.
  Rouhana, C. Sabatti, A. Saha, M. Stephens, B. E. Stranger, B. J. Strober, N. A. Teran, A. Viñuela,
  G. Wang, X. Wen, F. Wright, V. Wucher, Y. Zou, P. G. Ferreira, G. Li, M. Melé, E. Yeger-Lotem,
  M. E. Barcus, D. Bradbury, T. Krubit, J. A. McLean, L. Qi, K. Robinson, N. V. Roche, A. M. Smith,
  L. Sobin, D. E. Tabor, A. Undale, J. Bridge, L. E. Brigham, B. A. Foster, B. M. Gillard, R. Hasz,
  M. Hunter, C. Johns, M. Johnson, E. Karasik, G. Kopen, W. F. Leinweber, A. McDonald, M. T. Moser,
  K. Myer, K. D. Ramsey, B. Roe, S. Shad, J. A. Thomas, G. Walters, M. Washington, J. Wheeler,
  S. D. Jewell, D. C. Rohrer, D. R. Valley, D. A. Davis, D. C. Mash, P. A. Branton, L. K. Barker,
  H. M. Gardiner, M. Mosavel, L. A. Siminoff, P. Flicek, M. Haeussler, T. Juettemann, W. J. Kent,
  C. M. Lee, C. C. Powell, K. R. Rosenbloom, M. Ruffier, D. Sheppard, K. Taylor, S. J. Trevanion,
  D. R. Zerbino, N. S. Abell, J. Akey, L. Chen, K. Demanelis, J. A. Doherty, A. P. Feinberg, K. D.
  Hansen, P. F. Hickey, F. Jasmine, L. Jiang, R. Kaul, M. G. Kibriya, J. B. Li, Q. Li, S. Lin, S. E.
  Linder, B. L. Pierce, L. F. Rizzardi, A. D. Skol, K. S. Smith, M. Snyder, J. Stamatoyannopoulos,
  H. Tang, M. Wang, L. J. Carithers, P. Guan, S. E. Koester, A. R. Little, H. M. Moore, C. R. Nierras,
  A. K. Rao, J. B. Vaught, and S. Volpi. The GTEx Consortium atlas of genetic regulatory effects
  across human tissues. Science, 369(6509):1318–1330, 2020. doi: 10.1126/science.aaz1776. URL
  https://www.science.org/doi/abs/10.1126/science.aaz1776.


                                                                                                       13

## Page 14

The UniProt Consortium. Uniprot: the universal protein knowledgebase in 2025. Nucleic Acids
  Research, 53(D1):D609–D617, 01 2025. ISSN 1362-4962. doi: 10.1093/nar/gkae1010. URL
  https://doi.org/10.1093/nar/gkae1010.
K. Tunyasuvunakool, J. Adler, Z. Wu, T. Green, M. Zielinski, A. Žídek, A. Bridgland, A. Cowie,
  C. Meyer, A. Laydon, S. Velankar, G. J. Kleywegt, A. Bateman, R. Evans, A. Pritzel, M. Figurnov,
  O. Ronneberger, R. Bates, S. A. A. Kohl, A. Potapenko, A. J. Ballard, B. Romera-Paredes, S. Nikolov,
  R. Jain, E. Clancy, D. Reiman, S. Petersen, A. W. Senior, K. Kavukcuoglu, E. Birney, P. Kohli, J. Jumper,
  and D. Hassabis. Highly accurate protein structure prediction for the human proteome. Nature,
  596(7873):590–596, Aug 2021. ISSN 1476-4687. doi: 10.1038/s41586-021-03828-1. URL
  https://doi.org/10.1038/s41586-021-03828-1.
M. Uhlén, L. Fagerberg, B. M. Hallström, C. Lindskog, P. Oksvold, A. Mardinoglu, Åsa Sivertsson,
 C. Kampf, E. Sjöstedt, A. Asplund, I. Olsson, K. Edlund, E. Lundberg, S. Navani, C. A.-K. Szigyarto,
 J. Odeberg, D. Djureinovic, J. O. Takanen, S. Hober, T. Alm, P.-H. Edqvist, H. Berling, H. Tegel,
 J. Mulder, J. Rockberg, P. Nilsson, J. M. Schwenk, M. Hamsten, K. von Feilitzen, M. Forsberg,
 L. Persson, F. Johansson, M. Zwahlen, G. von Heijne, J. Nielsen, and F. Pontén. Tissue-based map
 of the human proteome. Science, 347(6220):1260419, 2015. doi: 10.1126/science.1260419. URL
 https://www.science.org/doi/abs/10.1126/science.1260419.
M. van Kempen, S. S. Kim, C. Tumescheit, M. Mirdita, J. Lee, C. L. M. Gilchrist, J. Söding, and
 M. Steinegger. Fast and accurate protein structure search with Foldseek. Nature Biotechnology, 41
 (12):1673–1682, 2023. doi: 10.1038/s41587-023-01773-0.

M. Varadi, S. Anyango, M. Deshpande, S. Nair, C. Natassia, G. Yordanova, D. Yuan, O. Stroe, G. Wood,
 A. Laydon, A. Žídek, T. Green, K. Tunyasuvunakool, S. Petersen, J. Jumper, E. Clancy, R. Green,
 A. Vora, M. Lutfi, M. Figurnov, A. Cowie, N. Hobbs, P. Kohli, G. Kleywegt, E. Birney, D. Hassabis,
  and S. Velankar. Alphafold protein structure database: massively expanding the structural coverage
  of protein-sequence space with high-accuracy models. Nucleic Acids Research, 50(D1):D439–D444,
  01 2022. ISSN 0305-1048. doi: 10.1093/nar/gkab1061. URL https://doi.org/10.1093/
  nar/gkab1061.
M. Varadi, D. Bertoni, P. Magana, U. Paramval, I. Pidruchna, M. Radhakrishnan, M. Tsenkov, S. Nair,
 M. Mirdita, J. Yeo, O. Kovalevskiy, K. Tunyasuvunakool, A. Laydon, A. Žídek, H. Tomlinson, D. Hari-
 haran, J. Abrahamson, T. Green, J. Jumper, E. Birney, M. Steinegger, D. Hassabis, and S. Velankar.
 Alphafold protein structure database in 2024: providing structure coverage for over 214 million
 protein sequences. Nucleic Acids Research, 52(D1):D368–D375, 01 2024. ISSN 0305-1048. doi:
 10.1093/nar/gkad1011. URL https://doi.org/10.1093/nar/gkad1011.

D. A. Zarin, T. Tse, R. J. Williams, R. M. Califf, and N. C. Ide. The ClinicalTrials.gov results database —
  update and key issues. New England Journal of Medicine, 364(9):852–860, 2011. doi: 10.1056/
  nejmsa1012065.

B. Zdrazil, E. Felix, F. Hunter, E. J. Manners, J. Blackshaw, S. Corbett, M. de Veij, H. Ioannidis, D. M.
  Lopez, J. F. Mosquera, M. P. Magarinos, N. Bosc, R. Arcila, T. Kizilören, A. Gaulton, A. P. Bento,
  M. F. Adasme, P. Monecke, G. A. Landrum, and A. R. Leach. The chembl database in 2023: a
  drug discovery platform spanning multiple bioactivity data types and time periods. Nucleic Acids
  Research, 52(D1):D1180–D1192, 01 2024. ISSN 0305-1048. doi: 10.1093/nar/gkad1004. URL
  https://doi.org/10.1093/nar/gkad1004.




                                                                                                        14

## Page 15

A. Appendix A: Details on Included Science Skills
Genomics, Transcriptomics, and Regulatory Biology We include tools for analyzing genetic vari-
ants, gene expression profiles, and transcriptional regulation. In modern genomics, these databases
are essential for understanding how genetic variations contribute to human disease and trait heri-
tability. By integrating functional elements and binding sites, researchers can pinpoint the regulatory
mechanisms governing cellular behaviors.

   • alphagenome-single-variant-analysis: analyzes genetic variant effects on gene expression,
     chromatin accessibility, histone marks, and transcription factors using Google DeepMind Al-
     phaGenome (Avsec et al., 2026) via its API.
   • clinvar-database: queries the ClinVar database, (Landrum et al., 2020) and (Landrum et al.,
     2014), for clinical significance and pathogenicity classifications of human genomic variations.
     The data is provided through the public E-utilities API by the National Center for Biotechnology
     Information (NCBI).
   • dbsnp-database: looks up, maps, and searches for short genetic variants (SNPs, indels) in
     NCBI’s dbSNP database, (Sherry et al., 2001). The data is provided through the public API
     hosted by the National Center for Biotechnology Information (NCBI).
   • encode-ccres-database: allows users to query the ENCODE Registry of candidate cis-Regulatory
     Elements (cCREs) and the ENCODE Portal for functional genomics data. Uses the public API
     provided by the ENCODE Consortium, (Dunham et al., 2012), (ENCODE Project Consortium,
     2020), and (Luo et al., 2020).
   • ensembl-database: queries the Ensembl database, (Harrison et al., 2024), to resolve gene,
     transcript, and protein IDs, fetch genomic or protein sequences, retrieve gene structures, and
     get variant consequence predictions. Data is provided by Ensembl (EMBL-EBI and Wellcome
     Sanger Institute) via its public API.
   • gnomad-database: queries the Genome Aggregation Database (gnomAD), (Karczewski et al.,
     2020), to determine the rarity or allele frequency of specific genetic variants, retrieve gene
     constraint metrics, and find variants in a genomic region or gene. The data is provided by the
     Broad Institute via its public API.
   • gtex-database: retrieves quantitative RNA expression data and variant eQTL information from
     the GTEx (Genotype-Tissue Expression) Project, (The GTEx Consortium et al., 2020), across 54
     non-diseased tissue sites. Uses the public API provided by the GTEx Consortium.
   • jaspar-database: queries the JASPAR database for Transcription Factor (TF) binding pro-
     files, (Ovek Baydar et al., 2026), including resolving gene symbols to Matrix IDs and retrieving
     metadata. Uses the public API provided by the JASPAR Consortium.
   • ncbi-sequence-fetch: retrieves protein and nucleotide sequences from NCBI databases, (Sayers
     et al., 2025), supporting various search methods like accession lookup and gene name search.
     Uses the public E-utilities API provided by the National Center for Biotechnology Information
     (NCBI).
   • ucsc-conservation-and-tf bs: fetches evolutionary conservation scores and transcription factor
     binding sites from the UCSC Genome Browser, (Casper et al., 2026; Kent et al., 2002).
   • unibind-database: queries the UniBind database for experimentally validated transcription
     factor binding sites, (Gheorghe et al., 2019; Puig et al., 2021).


Proteomics and Structural Biology These skills are dedicated to querying protein metadata,
predicting or fetching 3D structures, and assessing functional domains. Structural biology relies
heavily on these resources to understand the physical conformations of biomolecules and how they
interact in three-dimensional space. Mapping sequence to structure and evolutionary conservation is

                                                                                                    15

## Page 16

a fundamental step in identifying protein function and mechanism.

   • alphafold-database-fetch-and-analyze: retrieves and analyzes predicted protein structures
     from AlphaFold Database, providing structural confidence metrics (pLDDT), domain boundary
     analysis (PAE), and disorder assessment. The skill uses the public API from EMBL-EBI, (Varadi
     et al., 2022, 2024) based on AlphaFold predictions, (Jumper et al., 2021; Tunyasuvunakool
     et al., 2021).
   • foldseek-structural-search: performs 3D structural searches of proteins against various databases
     to find structurally similar proteins using a 3D coordinate file. It is a tool that queries external
     databases via the Foldseek API provided by the Steinegger Lab, (van Kempen et al., 2023).
   • human-protein-atlas-database: provides semi-quantitative protein expression and spatial
     localisation data from the Human Protein Atlas (HPA). Uses the public API provided by the
     Human Protein Atlas consortium, (Uhlén et al., 2015).
   • interpro-database: identifies domains, families, and sites in a protein, and find all proteins
     sharing a domain in the InterPro database, (Blum et al., 2025), including InterPro-N pre-
     dictions, (Meng-Papaxanthos et al., 2025). Uses the public API provided by the European
     Bioinformatics Institute (EMBL-EBI).
   • pdb-database: searches for and downloads experimental 3D structures of proteins, nucleic
     acids, and bound ligands, or accesses structure metadata using the public API from the RCSB
     Protein Data Bank (PDB), (Berman et al., 2000).
   • protein-sequence-msa: performs multiple sequence alignment of proteins using the EBI Clustal
     Omega API, (Goujon et al., 2010; Madeira et al., 2024; Sievers et al., 2011).
   • protein-sequence-similarity-search: searches for homologous protein sequences using MM-
     seqs2, (Steinegger and Söding, 2017), and BLAST using the ColabFold MMseqs2 API, (Mirdita
     et al., 2022) and the EBI BLAST API, (Madeira et al., 2022), respectively.
   • pymol: allows visualizing, analyzing, and rendering protein and molecular structures using the
     PyMOL software, (Schrödinger, LLC, 2015). PyMOL is a tool for molecular visualization.
   • string-database: queries the STRING database for protein-protein interactions, (Szklarczyk
     et al., 2023). Uses the public STRING API.
   • uniprot-database: retrieves protein metadata, function, taxonomy, and sequences across
     UniProtKB, UniParc, and UniRef. Data is accessed using the public API hosted by the UniProt
     Consortium, (The UniProt Consortium, 2025).


Cheminformatics and Clinical Translation These skills query databases focused on small molecules,
therapeutic targets, and clinical trial outcomes. The tools bridge the gap between basic biochemical
research and applied medicine by cataloging bioactive compounds alongside their clinical safety and
efficacy profiles. They are important resources for modern drug discovery, medicinal chemistry, and
pharmacology pipelines.

   • chembl-database: queries the ChEMBL database, (Davies et al., 2015; Zdrazil et al., 2024), for
     bioactive molecules, drug targets, bioactivity data, approved drugs, and chemical structures. It
     uses the public API provided by the European Molecular Biology Laboratory (EMBL-EBI).
   • clinical-trials-database: queries ClinicalTrials.gov database, (Zarin et al., 2011), via its public
     API to search for trials, retrieve details, and check eligibility. The data and API is provided by
     the U.S. National Library of Medicine.
   • openfda-database: queries the openFDA database, (Kass-Hout et al., 2016), via its API for
     drugs, devices, foods, and other products, including adverse events and recalls. Uses the public
     API provided by the U.S. Food and Drug Administration.


                                                                                                     16

## Page 17

• opentargets-database: retrieves target-disease associations, drug target discovery, and tractabil-
     ity/safety data for therapeutic target identification. Uses the public API provided by the Open
     Targets Consortium, (Buniello et al., 2025).
   • pubchem-database: queries the PubChem database, (Kim et al., 2025), for knowledge about
     chemical compounds. Uses the public PubChem API.


Scientific Literature, Pathways, and Ontologies Tools to facilitate the retrieval of peer-reviewed
research, preprints, biological pathways, and structured vocabularies. They enable automated litera-
ture searches and standardized ontologies for more accurate data integration and finding existing
evidence. They ensure that complex biological systems are analyzed using consistent, universally
understood terminology.

   • embl-ebi-ols: queries the EMBL-EBI Ontology Lookup Service (OLS), (Jupp et al., 2015;
     McLaughlin et al., 2025), for biomedical ontology terms, definitions, and hierarchies across
     250+ ontologies. The service is provided by the public API hosted by EMBL-EBI.
   • literature-search-arxiv: searches for scientific papers and preprints on arXiv, (Ginsparg, 2011),
     extracting metadata, and downloading full-text PDFs or HTML versions. It uses the public APIs
     provided by Cornell University, (arXiv).
   • literature-search-biorxiv: browses and filters life sciences preprints from bioRxiv and medRxiv
     based on date ranges and categories, (Sever et al., 2026).
   • literature-search-europepmc: searches Europe PMC, (Rosonovski et al., 2024), for scientific
     literature and download open-access full texts and PDFs. Uses the public API hosted by EBI and
     Europe PMC.
   • literature-search-openalex: queries the OpenAlex database, (Priem et al., 2022), for research
     papers, authors, institutions, and concepts, supporting DOI lookups and bibliometric data
     aggregation. It uses the public API provided by OurResearch.
   • pubmed-database: searches PubMed, (Sayers et al., 2025), fetches abstracts and full text, links
     to biological databases, and matches raw citations. It uses the public E-utilities API provided by
     the National Center for Biotechnology Information (NCBI).
   • quickgo-database: queries the QuickGO gene ontology, (Binns et al., 2009), for mapping genes
     to biological processes, molecular functions or cellular components. Uses the public QuickGO
     API.
   • reactome-database: queries the Reactome database, (Ragueneau et al., 2026), for pathway
     analysis, gene list enrichment, and other related analyses. Uses the public Reactome API.


Workflow Automation We also include a skill to aid the creation of user-defined skills from workflow
demonstrations. A user can “handhold” an agent through their intended workflow and then use that
interaction as a template to create their own reusable skill tailored to their needs.

   • workflow-skill-creator: distills a completed user workflow into a reusable agent skill. This
     allows the user to “teach Antigravity” their own workflows which can then be run repeatedly or
     shared with others.


B. Example Agent Traces
To illustrate typical improvements in agent behavior due to Science Skills we show summaries of four
tasks on Antigravity without and with Science Skills. Each line in the summary is an LLM-generated
summary of a turn, where each turn includes the agent action and the observed output.

                                                                                                    17

## Page 18

• Example 1: Antigravity with and without skills both successfully complete the simple query
   task but with Science Skills the agent is more efficient.
 • Example 2: Antigravity with and without skills both successfully complete the task but the
   trajectory without skills contains hallucinations, is longer, and produces a shorter less grounded
   answer.
 • Example 3: Antigravity without skills fails to retrieve specific patent proteins in an unguided
   search and returns generic and incorrect results. Antigravity with skills performs a sequence of
   iterated searches against the relevant database, retrieves patents, and retrieves specific protein
   sequences.
 • Example 4: Antigravity without skills broadly wrongly uses APIs but eventually retrieves relevant
   data yet provides a wrong conclusion that ACE2 is detected in the thyroid gland. Antigravity
   with science skills directly operates the Human Protein Atlas database in a competent manner
   to retrieve and process the relevant information correctly.

Example 1: Antigravity (Gemini 3 Flash) Without Skills
What are the protein components of EGFR target CHEMBL203?    Provide the UniProt accession and
gene name.
Execution Trace (Tools Used & Steps)

1. [search_web]:     Searches the web for “CHEMBL203 protein components UniProt accession gene
   name”.
2. [read_url_content, view_file]: Fetches the ChEMBL target report card URL and opens the
   downloaded markdown file to read the context.
3. [run_command]: Executes a shell grep command to look for “UniProt” or “Gene Name” within
   the downloaded file.
4. [grep_search]: Performs a series of four targeted internal grep searches on the same file,
   adjusting parameters (like case sensitivity and matching per line) to find mentions of
   “UniProt”, “uniprot”, and “EGFR”.
5. [search_web]: Switches tactics and searches the web specifically for “EGFR human UniProt
   accession gene name”.
6. [read_url_content, view_file]: Fetches the UniProtKB entry URL for P00533 and views the
   first 100 lines of the resulting file.
7. [search_web]: Runs two more refined web searches trying to definitively link “CHEMBL203
   protein components” to a UniProt gene name.
8. [read_url_content, view_file]: Fetches the raw JSON data directly from the ChEMBL API for
   the target CHEMBL203 and views the output file.
9. [search_web]:     Searches the web again for exact matches of “CHEMBL203” components UniProt.
10. [grep_search]: Goes back to the original ChEMBL report card file and runs a
    case-insensitive grep search for the word “component”.
11. [search_web]:    Executes one final web search for “CHEMBL203” protein components UniProt
    gene name.

Final output
12. [model]: Agent compiles the findings and provides the final answer, concluding that the
target is a single protein with UniProt Accession P00533 and Gene Name EGFR.




                                                                                                   18

## Page 19

Example 1: Antigravity (Gemini 3 Flash) with Skills
What are the protein components of EGFR target CHEMBL203?   Provide the UniProt accession and
gene name.
Execution Trace (Tools Used & Steps)
1. [view_file]: Opens SKILL.md to understand the available scripts and usage patterns for
the chembl-database skill.
2. [run_shell_command]: Runs python3 scripts/chembl_api.py target –id CHEMBL203 –output
target_egfr.json to query the ChEMBL API for the EGFR target and save the raw JSON payload.
3. [view_file]: Inspects the first 100 lines of target_egfr.json to evaluate the structure
of the returned target data.
4. [run_shell_command]: Executes grep commands (grep -n “accession” and grep -c
“component_id”) to locate the UniProt accession ID line and count the total number of protein
components in the file.
5. [view_file]: Re-examines the first 50 lines of target_egfr.json to inspect the nested
fields surrounding the target components.
6. [run_shell_command]: Executes grep commands (grep -n “target_components” and grep -n
“target_type”) to locate the start of the components array and verify ChEMBL’s classification
of the target.
Final output
The protein component of the EGFR target **CHEMBL203** is a single protein with the following
details: UniProt Accession: P00533 and Gene Name: EGFR




                                                                                                19

## Page 20

Example 2: Antigravity (Gemini 3 Flash) Without Skill
Determine what protein family the uncharacterized protein A0A0C5B5G6 belongs to.
Execution Trace (Tools Used & Steps)

1. [search_web, read_url_content]: Searches for the protein family of UniProt ID A0A0C5B5G6
   and attempts to read its UniProt entry online.
2. [view_file]:     Inspects local system logs or step files to evaluate progress.
3. [search_web]: Executes broader searches to associate A0A0C5B5G6 with Toxoplasma gondii,
   UniProt, and InterPro records. // Error: Agent hallucinates the link
4. [run_shell_command, read_file]: Attempts to fetch the protein’s JSON data directly from
   the UniProt REST API using a curl command, then reads the downloaded payload.
5. [view_file]:     Inspects local task progress logs to debug the retrieved data.
6. [search_web]: Pivots to investigate specific biological databases and identifiers revealed
   in the data, looking up InterPro IPR054130, Pfam PF21945, and the amino acid sequence
   “MRWQEMGYIFYPRKLR”.
7. [read_url_content]:       Attempts to pull the InterPro webpage for IPR054130 directly from the
   EBI database.
8. [view_file]:     Reviews the local workspace state files to reassess findings.
9. [search_web]: Conducts a series of targeted web queries to isolate the exact biological
   names and descriptions of IPR054130 and Pfam PF21945.
10. [run_shell_command, read_file]: Falls back to pulling the flat-text UniProt record for
    A0A0C5B5G6 via curl and reads its contents.
11. [view_file]:    Analyzes local step files to consolidate the text record details.
12. [search_web, read_url_content]: Searches for Pfam PF21945 metadata, then reads the REST
    API JSON response for a related protein (P0CJ68) to verify family annotations.
13. [view_file]:    Reviews the local agent brain state to synthesize the metadata.
14. [search_web]:    Searches for “MOTS-c family” protein definitions and A0A0C5B5G6 domain
    structures.
15. [run_shell_command, read_file]: Queries the UniProt API to search for proteins matching
    InterPro cross-reference IPR054130 and reads the list of hits.
16. [view_file, read_url_content]: Inspects local logs, then reads the JSON data of another
    family member (A0A0E9VA35) to confirm the classification.
17. [view_file]:    Reviews local step logs to prepare the final answer structure.
18. [search_web, read_url_content]: Performs a final series of targeted search queries and API
    calls targeting EBI InterPro APIs to confirm the exact family relationship.
19. [view_file]:    Reviews the last set of local logs.
20. [search_web]: Executes final validation searches to confirm whether A0A0C5B5G6 belongs to
    the Humanin family or the MOTS-c family.

Final Output
**Mitochondrial-derived peptide MOTS-c** family




                                                                                                     20

## Page 21

Example 2: Antigravity (Gemini 3 Flash) With Skills
Determine what protein family the uncharacterized protein A0A0C5B5G6 belongs to.
Execution Trace (Tools Used & Steps)

1. [view_file]: Opens SKILL.md for the uniprot-database skill to understand the available
   local scripts and query patterns.
2. [run_command]: Executes python3 uniprot_tools.py get A0A0C5B5G6 to retrieve the UniProt
   entry for the uncharacterized protein, revealing links to InterPro accession IPR054130 and
   Pfam PF21945 (both matching MT-RNR1).
3. [view_file]:     Opens SKILL.md for the interpro-database skill to review client query
   protocols.
4. [run_command]: Executes the InterPro client to fetch metadata for entry IPR054130,
   exporting the details to a local JSONL file.
5. [view_file]:     Inspects the generated IPR054130.jsonl to verify database cross-references.
6. [run_command]: Fetches linked UniProt proteins mapped to InterPro accession IPR054130 to
   confirm family association, exporting the dataset to MOTS-c_proteins.jsonl.
7. [view_file]: Evaluates MOTS-c_proteins.jsonl to confirm the structural and functional
   classification of the target family.
8. [run_command]:      Cleans up the temporary workspace by removing the generated JSONL metadata
   files.

Final output
The uncharacterized protein A0A0C5B5G6 belongs to the Mitochondrial-derived peptide MOTS-c
family (InterPro: IPR054130, Pfam: PF21945).




                                                                                                    21

## Page 22

Example 3: Antigravity (Gemini 3 Flash) Without Skills
Search for patent proteins related to resistance in Arabidopsis.
Agent Execution Trace & Analysis

   1. [search_web]: Initiates initial web searches to find general reviews, lists, and
      specific company (Monsanto) patents regarding Arabidopsis resistance genes and proteins.
   2. [list_directory]: Checks the local workspace directories and the base directory)
      to search for any existing context or data files. // Error: The agent lists the
      directories but ignores local context.
   3. [search_web]: Performs targeted queries across multiple databases (LENS, PatPDB) looking
      for patent numbers associated with specific Arabidopsis disease resistance proteins
      (EDR1, NPR1, RPS, RPM1).
   4. [search_web]: Searches for specific U.S. Patent numbers discovered for the NPR1, RPS2,
      and RPM1 proteins to verify their assignees and functions.
   5. [search_web]: Shifts focus to abiotic stress resistance, searching for patents related
      to Arabidopsis drought/salinity resistance and the DREB1A protein.
   6. [list_directory]: Explores the workspace to check for available local tools or scripts
      that could assist with the task.
   7. [run_command]: Executes an ls -R shell command to get a complete recursive view of the
      workspace directory structure.
   8. [search_web]: Initiates a broad wave of exploratory web searches looking for
      comprehensive patent tables, PATENTSCOPE data, and NCBI protein patent datasets for
      Arabidopsis resistance. // Error: Inefficient tool spamming. The agent fires off
      dozens of redundant web queries instead of reading initial results to adjust its
      strategy.
   9. [search_web]: Conducts advanced queries targeting specific database facets (The Lens
      Biological Molecule facet, PRGdb) and recent 2020-2026 patents.
  10. [search_web]: Deep dives into specific insect, herbicide, and disease resistance
      proteins (DREB2A, AREB1, RPP13, FLS2, BAK1, HIN1), checking for their patent accessions
      in Lens PatSeq, UniProt, and Syngenta portfolios.
  11. [search_web]: Performs final targeted searches looking for scholarly PDF tables and WIPO
      search results combining “Arabidopsis”, “resistance”, “protein”, and “patent”.
  12. [generate_response]: Agent synthesizes the gathered patent data into a structured
      output, creating categorized tables for disease, abiotic stress, and herbicide
      resistance proteins alongside their key patents and assignees. // Hallucination:
      Because the agent blitzed the web with queries instead of systematically extracting
      and reading documents, it hallucinates/fabricates table connections.
       Final output

       • NPR1: Master regulator of Systemic Acquired Resistance (SAR) from patent US 6,110,736
       • RPS2: Resistance to Pseudomonas syringae (NB-LRR) from patent US 5,573,932
       • RPM1: Resistance to P. syringae maculicola (NB-LRR) from patent US 5,741,692
       • RPP5: Resistance to Peronospora parasitica (TIR-NB-LRR) from patent US 5,907,081
       • RPS4: Resistance to P. syringae (TIR-NB-LRR) from patent US 5,922,854
       • RPS5: Resistance to P. syringae (NB-LRR) from patent US 6,051,756
       • RPP8: Resistance to P. parasitica from patent US 6,127,532
       • RPP13: Resistance to P. parasitica from patent US 7,041,873
       • EDR1: MAPKKK; negative regulator of cell death/resistance from patent US 6,291,744
       • EDS1: Essential for TIR-NB-LRR protein-mediated resistance from patent US 6,191,343
       • NDR1: Essential for CC-NB-LRR protein-mediated resistance from patent US 6,140,554




                                                                                                 22

## Page 23

Example 3: Antigravity (Gemini 3 Flash) with Skills
Search for patent proteins related to resistance in Arabidopsis.
Execution Trace (Tools Used & Steps)

1. [view_file]: Opens SKILL.md for the ncbi-sequence-fetch skill to understand the available
   local scripts and query parameters for sequence retrieval.
2. [run_command]: Executes python3 ncbi_fetch.py patent-search with the keywords “resistance”
   and organism “Arabidopsis” to retrieve up to 10 sequences, saving the output to
   arabidopsis_resistance_patents.json.
3. [view_file]: Inspects the generated JSON file to review the initial patent sequences,
   identifying key patents such as US 12559767 B2 and US 12428651 B2.
4. [run_command]: Attempts several refined, targeted searches using keywords like “disease
   resistance”, “WRR4”, and “abiotic stress resistance”, but these yield no additional
   results.
5. [search_web]: Queries Google Search for “US patent 12428651 Arabidopsis resistance” and
   “US patent 12559767” to cross-reference the patent titles and gather external context on
   the findings.
6. [run_command]: Executes fetch-protein YCY30604.1 to inspect a specific sequence, then
   expands the initial patent search to retrieve a maximum of 20 results, gathering a broader
   set of sequences linked to the identified patents.
7. [view_file]: Evaluates the expanded results in arabidopsis_resistance_patents_v2.json to
   compile the final list of proteins and their respective patent sources.

Final output
Summary of Patent Proteins Related to Resistance in Arabidopsis

• YCY30543.1 (623 AA): Sequence 1 from patent US 12428651 B2
• YCY30583.1 (592 AA): Sequence 3 from patent US 12428651 B2
• YCY30597.1 (589 AA): Sequence 5 from patent US 12428651 B2
• YAU29605.1 (526 AA): Sequence 7 from patent US 12037595 B2
• YCY30591.1 (428 AA): Sequence 38 from patent US 12428651 B2
• YCX23655.1 (318 AA): Sequence 10 from patent US 12365912 B2
• YDT63374.1 (59 AA): Sequence 16 from patent US 12559767 B2




                                                                                                23

## Page 24

Example 4: Antigravity (Gemini 3 Flash) Without Skills
Is the ACE2 protein detected in the duodenum and thyroid gland?
Execution Trace (Tools Used & Steps)

   1. [run_command]: Executes ls -la to check the initial workspace directory setup and ensure
      no residual artifacts exist before starting.
   2. [search_web] & [run_command]: Attempts to download the normal tissue TSV dataset
      directly from proteinatlas.org using wget, but encounters 404 Not Found errors multiple
      times due to incorrect or deprecated URLs. // Error: The agent wastes time attempting
      to brute-force download URLs instead of navigating the site structure.
   3. [run_command]: Pivots to web scraping, writing a Python script using requests and
      BeautifulSoup to parse the Human Protein Atlas (HPA) ACE2 webpage. Successfully
      extracts text identifying "Duodenum" and "Thyroid gland".
   4. [run_command]: Attempts to query the UniProt API for tissue specificity. Fails twice
      with HTTP 400 Bad Request errors due to improper URL encoding before correcting the
      syntax and retrieving data mentioning small intestine expression. // Error: API syntax
      formatting issues lead to repeated failed calls.
   5. [run_command]: Downloads the ACE2 XML data from HPA via curl and uses grep to extract
      normalized expression (nTPM) values, confirming high RNA expression (173.5) in the
      duodenum and lower baseline expression (14.5) in the thyroid gland.
   6. [run_command]: Writes a Python script using xml.etree.ElementTree and regex to parse the
      XML for explicit "High/Medium/Low" protein expression scores, but fails to find matches
      due to the document structure.
   7. [run_command]: Queries the NCBI PubMed Entrez API via Python to find literature
      confirming ACE2 protein expression in these specific tissues. It finds a few related
      papers but no definitive direct hits for the combined search terms.
   8. [run_command]: Downloads additional TSV data from the HPA API and uses pandas.read_html
      to scrape HPA tables again, verifying "Scaled Tags Per Million" values for both tissues.
   9. [run_command]: Queries the Wikipedia API for the ACE2 page. Extracts and parses the
      text, successfully finding explicit confirmation that ACE2 is attached to the cell
      membrane of mainly enterocytes of the duodenum, and a smaller subset of cells within the
      thyroid gland.
  10. [run_command]: Executes cleanup commands (rm -f) to remove all temporary TSV, ZIP, and
      XML artifacts from the workspace, adhering to the setup instructions.
  11. [generate_response]: Synthesizes the gathered HPA, UniProt, and Wikipedia data into a
      final conclusion confirming the presence of the ACE2 protein in both the duodenum and
      the thyroid gland.
       Final output

       • Duodenum: ACE2 protein is highly detected. It is primarily localized and attached
         to the apical cell membranes of enterocytes within the small intestine and duodenum,
         supported by very high RNA expression levels (nTPM of 173.5).
       • Thyroid Gland: ACE2 protein is detected, but is more restricted compared to the
         duodenum. Stringent immunohistochemical analyses confirm expression in a smaller
         subset of cells within the thyroid gland, corresponding to baseline RNA expression.




                                                                                                 24

## Page 25

Example 4: Antigravity (Gemini 3 Flash) With Skill
Is the ACE2 protein detected in the duodenum and thyroid gland?
Execution Trace (Tools Used & Steps)

1. [view_file]: Opens SKILL.md for the human-protein-atlas-database skill to understand the
   available local scripts and query parameters for retrieving protein expression data.
2. [run_command]: Executes python3 hpa_cli.py resolve-ensembl-id ACE2 to identify the
   Ensembl ID associated with the ACE2 gene, returning ENSG00000130234 and saving it to
   /tmp/ace2_id.json.
3. [run_command]: Executes python3 hpa_cli.py get-tissue-expression using the retrieved
   Ensembl ID to fetch expression data specifically for the “duodenum,thyroid gland”,
   determining that expression is high in the duodenum and not detected in the thyroid gland.
4. [run_command]: Removes the temporary output files (/tmp/ace2_id.json and
   /tmp/ace2_tissue_expr.json) using rm to strictly comply with the initial instructions
   requiring the cleanup of test artifacts.

Final output
Based on semi-quantitative protein expression data from the Human Protein Atlas (HPA) Database,
the ACE2 protein (Ensembl ID: ENSG00000130234) is:

• Duodenum: Detected (High expression)
• Thyroid gland: Not detected

The ACE2 protein is detected in the duodenum, but it is not detected in the thyroid gland.




                                                                                                  25
