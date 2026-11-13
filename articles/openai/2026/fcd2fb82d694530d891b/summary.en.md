---
article_id: fcd2fb82d694530d891b
source_content_hash: 19b82fd8794cfd2928c662f822b943f3aafdab8d49e62064edcf5cfb68507c51
source_summary_hash: c471cdc8d0b3a8ffab3e470d24346886cef9a254d043694ef5192bda2c967fb0
generated_at: '2026-11-13T15:45:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Removing additional task context substantially reduced performance
  at every reasoning effort,
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 5cd62f3fb2c020733ee8c2c8a5a2341aca62ceb827a49ddf0e74cd82d5753130
---

# LifeVal: Evaluating agent capabilities on personalized everyday tasks

LifeVal prioritizes everyday tasks using time-use surveys and willingness to pay for digital assistance: 3,837 people completed the questionnaire, 1,826 remained after screening, and their responses produced a collection distribution across 148 activity categories; approximately $1.7 trillion represents estimated annual US willingness to pay for a hypothetical perfect assistant, not actual revenue or realized benefits. The final evaluation contains 169 tasks whose authors draw on practical experience to supply de-identified conversations, memories, reference files, and personal context, followed by at least three rounds of human review and testing of GPT-5.2, 5.4, 5.5, 5.6, and GPT-6 Astra in simulated application environments; graders check responses, artifacts, and backend state changes, separately inspect environment cheating, and achieve a human–automated scoring correlation of 0.864 across 30 runs. Later models generally score higher, but incorrect information and advice persist, with Astra more often failing to complete necessary actions or verify information; personalization ablations show that removing additional task context substantially reduces performance while removing historical conversations has less impact, and moving additional context into conversation history reduces the pass rate for corresponding criteria from 55.8% to 41.5%, suggesting a continuing bottleneck in retrieving and using historical information, although some inspected successes could obtain the information elsewhere and therefore do not establish that the model actually read the conversations.

## Practical use

The report offers reusable ideas for personal-assistant evaluation by combining user context, explicit grading criteria, actual artifacts, and environment state changes. Information-removal and relocation experiments help distinguish task-execution ability from the ability to use historical information.

## Evidence and limitations

The willingness-to-pay survey primarily covers English-speaking US respondents and relies on a hypothetical perfect assistant and self-reported valuations, so it cannot directly establish actual market demand; human validation of automated grading covers only GPT-5.5 runs on 30 tasks, and the browsing cache was not frozen, allowing results to vary across runs. The supplied text does not provide numerical scores from the main results figure, so individual model scores cannot be inferred, and the main text and limitations section give inconsistent years for the time-use data.

[Source](https://arxiv.org/pdf/2611.06687)
