# AlphaCode 2 Technical Report

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/9685851543135291fb712aaa0023b9c03260518a453e0878c2f77ccabe4e2a9a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-12-06

AlphaCode 2 is a competitive programming system powered by Gemini Pro, comprising five components: a policy model, massive sampling, filtering, clustering, and a scoring model. It samples up to one million C++ programs per problem, filters out roughly 95% via public tests, generates new test inputs with a dedicated model and clusters by runtime behavior, then a second fine-tuned Gemini Pro scoring model picks one candidate from each of the 10 largest clusters, submitting at most 10 solutions. The policy model, trained toward GOLD, is first fine-tuned on an updated CodeContests dataset (~15,000 problems, 30 million human code samples) and then on higher-quality data. Across 12 Codeforces contests with 8,000+ participants (77 problems), AlphaCode 2 solved 43% of problems—about 1.7x the original AlphaCode's 25%—estimated at the 85th percentile, exceeding 99.5% of competitors in its best two contests; it matches the original's million-sample performance with only ~100 samples, a ~10,000x sample-efficiency gain. The report notes the system relies on heavy trial-and-error and filtering, making it costly and hard to scale; with human-specified additional filters it would exceed the 90th percentile.

## Practical use

Shows the full pipeline design of a competition-level code generation system: fine-tuning strategy, allocation of a million-sample budget, execution-behavior-based clustering and scoring reranking, and a log-linear relation between sample count and solve rate—useful for code generation, sampling-based search, and candidate reranking engineering.

## Evidence and limitations

Evaluation covers only 77 problems from 12 Codeforces contests, and rankings are author estimates based on normalized scores and simulated time penalties rather than official standings. The system was not validated on general instruction-following programming tasks, the report itself flags high cost and dependence on filtering, and the speculation that Gemini Ultra would improve results is untested.

[Source](https://storage.googleapis.com/deepmind-media/AlphaCode2/AlphaCode2_Tech_Report.pdf)
