# AI tutoring can safely and effectively support students: An exploratory RCT in UK classrooms

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/64bcc6a60e4977642a353b3cf17975321242e7dbe43ba59aa236594b2b4c475c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-11-11

This technical report describes an exploratory randomized controlled trial (May–June 2025) by Google and Eedi across five UK secondary schools (N=165 students in years 9–10), evaluating LearnLM (a Gemini 2.0 Flash model fine-tuned for pedagogy) as a chat tutor on the Eedi math platform. Expert tutors supervised all 3,617 of LearnLM's drafted messages with authority to approve, edit, or rewrite them; 76.4% (74.4% fully approved) needed zero or minimal changes, post-hoc audits found no harmful content, and only 5 messages (0.1%) contained factual errors. Bayesian regression on three learning outcomes showed LearnLM at 93.0% on second-attempt correctness, comparable to human tutors (91.2%) and well above static prompts (65.4%); misconception resolution was 95.4% vs 94.9%; on knowledge transfer LearnLM reached 66.2% vs 60.7% for human tutors (5.5 percentage points, 93.6% posterior probability). Tutor interviews praised its Socratic questioning but noted the need for human adjustment of pacing and socio-emotional details; informal simulation suggested tutor concurrent sessions rose from 2.3 to 3.5.

## Practical use

Demonstrates a real-classroom design for human-supervised AI tutoring with safety auditing, including full system prompts (Appendix D), tutor edit taxonomies, and Bayesian analysis methods — a reference design and baseline data for researchers building similar tutoring systems or classroom trials.

## Evidence and limitations

The trial was exploratory and small (165 students, five schools, math only), and all LearnLM messages were tutor-supervised, so results do not directly extrapolate to unsupervised deployment; the 95% credible interval for the knowledge-transfer advantage includes 0 (–1.4% to +12.4%), tutor throughput could not be measured rigorously (cost efficiency comes from post-hoc simulation), and the seven-week trial measured only immediate outcomes with limited generalization to interpretive subjects like history and literature, as the report itself states.

[Source](https://storage.googleapis.com/deepmind-media/LearnLM/learnLM_nov25.pdf)
