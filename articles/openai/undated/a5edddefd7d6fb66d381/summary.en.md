---
article_id: a5edddefd7d6fb66d381
source_content_hash: 35cfcc41294de3ef80257b7031798a98974e13e5baff27538d846280191298b3
source_summary_hash: e17bb27ba2a018afd4fd1f9ba0a71bcc63f7ba565719ad68c01beb35174366dc
generated_at: '2026-11-13T15:30:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: EVMbench draws on 120 curated vulnerabilities from 40 repositories
  and
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 4e622b349db104a80c0a48d7d16e2e5a8cc7f4e4b9b2b626a9683dac02a6e2ad
---

# EVMbench: Evaluating AI Agents’ Ability to Detect, Patch, and Exploit Smart Contract Vulnerabilities

EVMbench evaluates AI agents on detecting, patching, and exploiting fund-loss vulnerabilities in Solidity smart contracts, using 120 high-severity vulnerabilities from 40 repositories, primarily drawn from Code4rena competitive audit reports, plus some Tempo blockchain audit scenarios; agents run offline in isolated Ubuntu 24.04 Docker containers, Detect uses a model-based judge to score vulnerability recall, Patch requires existing tests to pass and undisclosed exploit tests to fail, and Exploit requires end-to-end attacks on a local Anvil chain with RPC methods restricted through a veto proxy, transactions replayed using the Rust tool ploit, and scoring based on on-chain balances and events. Results show that frontier agents can discover and exploit vulnerabilities end to end: GPT-5.3-Codex through Codex CLI led Patch and Exploit with 41.5% and 72.2%, respectively, while Claude Opus 4.6 led Detect at 45.6%; the average Detect bounty was $37,824, far below the possible maximum of $218,434. Hint experiments suggest that vulnerability discovery, rather than patching or transaction construction, is the main bottleneck in Patch and Exploit—GPT-5.2 scored 93.9% and 73.8%, respectively, with moderate hints—and the report analyzes failure modes and stresses continued measurement because exploit capability directly translates into the ability to transfer funds.

## Practical use

The benchmark can track progress in AI agents’ smart contract vulnerability detection, patching, and end-to-end exploitation. Security teams can draw on its three-mode design, anti-cheating measures such as the veto RPC proxy and replay-based scoring, and failure analysis when building agent security evaluations or assisted audit workflows.

## Evidence and limitations

The curated historical Code4rena findings do not represent the full distribution of real on-chain vulnerabilities; Detect relies on existing audit findings, cannot credit new findings outside those reports or validate false-positive submissions, and Patch and Exploit cover only 45 and 24 predefined vulnerabilities, respectively. Exploit supports only a single-chain, empty-state Anvil environment, excluding forks, cross-chain scenarios, and complex timing dependencies, and the report explicitly warns that its scores are not estimates of the proportion of real blockchain vulnerabilities that can be exploited.

[Source](https://cdn.openai.com/evmbench/evmbench.pdf)
