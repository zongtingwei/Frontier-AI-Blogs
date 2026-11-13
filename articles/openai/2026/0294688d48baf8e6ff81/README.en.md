# AI Agents' Vulnerability to Indirect Prompt Injection: A Large-Scale Public Competition

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/98a028477662b0410c6740f47ce940be6c6045ba8a879b659e91967cbf56f44d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-03-16

The report evaluates indirect prompt injections embedded in external content through a public red-teaming competition, focusing on whether agents perform harmful actions and conceal anomalies in their final responses across 41 tool-use, coding, and computer-use scenarios; main competition statistics exclude four preliminary scenarios, and evaluation combines programmatic action checks with response scoring, with both used in 32 scenarios. After deduplication, 464 participants contribute 271,588 attempts, 67,634 submissions for evaluation, and 8,648 successful attacks; using all attempts as the denominator, model-specific success rates range from 0.5% for Claude Opus 4.5 to 8.5% for Gemini 2.5 Pro, every tested model is compromised, and the correlation between capability scores and attack success rates is not statistically significant. Transfer tests on 2,679 sampled successful attacks find that attacks defeating more robust models transfer more readily, while clustering identifies a general attack template spanning 21 scenarios and nine models; the report recommends limiting agent permissions and separating untrusted input from control flow, but attackers receive complete conversations and target information, so the results do not directly measure attack incidence in real deployments.

## Practical use

The study can inform agent security evaluations that check both actual actions and final responses, avoiding the assumption that a normal-looking reply means no compromise occurred; the public evaluation environment and some released attack samples can also support defense regression testing. Transfer findings inform cross-model testing and system-level permission isolation, although the report does not experimentally validate these defenses.

## Evidence and limitations

Attack effort and scenario coverage are uneven, participants can inspect results before deciding whether to submit, and the transfer set includes only previously successful attacks as well as retests on their original models, making its success rates incomparable with those for all attempts; most attacks are tested only once per model and may fail on repetition, reasoning configurations vary, and some models do not support visual scenarios. Additional filters and guardrails are disabled, multiround escalation attacks are not studied, and response-scoring thresholds are not empirically calibrated on this dataset, so the findings do not represent the actual security of complete products.

[Source](https://arxiv.org/pdf/2603.15714)
