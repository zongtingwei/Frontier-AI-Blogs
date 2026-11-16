# CL-bench Life: Evaluating models on fragmented everyday context

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-30

The blog introduces CL-bench Life, a hand-curated benchmark with 405 context-task pairs and 5,348 human scoring rubrics, covering three scenario types: social communication, fragmented information and revisions, and behavioral records. Officially reported results: the 12 models evaluated at the time averaged a 14.5% task success rate, with the best model GPT-5.5 (High) at 22.2%, and pass rates rose noticeably when scoring thresholds were relaxed. Error analysis found the main problems were misinterpreting or misusing context, such as confusing speakers and relying on already-revised information; input length alone does not explain task difficulty.

## Practical use

Useful for comparing models' ability to integrate group chats, note revisions, and long-term activity records, and for distinguishing partial from full task completion via fine-grained scoring; also a reference for debugging speaker attribution, information updating, and event-linking errors.

## Evidence and limitations

Results are limited to the models, task set, and scoring conditions described in the blog; pass rates are sensitive to scoring thresholds and should not be equated with real personal-assistant reliability. The length-performance analysis alone does not establish failure causes, and the blog does not report validation of long-term memory or context organization.

[Source](https://hunyuan.tencent.com/blog/100039)
