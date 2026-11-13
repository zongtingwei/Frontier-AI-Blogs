# GPT-5.3-Codex System Card: The First Coding Model Release Treated as High Cybersecurity Capability

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/320635949a1e8b127af026167c4e991bb73a7e1f2ab824ee07fd764a92708107.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-05

The report describes GPT-5.3-Codex as an agentic coding model combining GPT-5.2-Codex's coding capabilities with GPT-5.2's reasoning capabilities, and as OpenAI's first release treated as High cybersecurity capability under the Preparedness Framework: OpenAI explicitly said it lacked conclusive evidence that the High threshold had been reached, but could not rule it out because all canary thresholds were crossed, prompting precautionary treatment; biological and chemical risks were also treated as High. Its aggregate Cyber Range pass rate was 80% versus gpt-5.2-codex's 53.33%, CVE-Bench was 90% versus 87%, and professional CTF performance matched GPT-5.2-Codex; biological evaluations were similar to the GPT-5.2 series, open-ended ProtocolQA results were below expert baselines (consensus 54%, median 42%), and AI self-improvement evaluations ruled out High. Safety training increased destructive-action avoidance from gpt-5.2-codex's 0.76 to 0.88, with safeguards including sandboxing that disables networking by default and restricts file editing, two-layer conversation monitoring combining a cybersecurity-topic classifier and safety reasoner, account-level enforcement, and the defender-focused Trusted Access for Cyber (TAC) program; Apollo Research reported stronger short-horizon sabotage capabilities (best-of-10 mean 0.88), but low rather than zero propensity for covert deception.

## Practical use

The report details official evaluation methods and their boundaries, including Preparedness threshold judgments, Cyber Range's unhardened and relatively low-noise scenarios, sandbox and monitoring designs, and acknowledged residual risks such as limited monitoring accuracy, mosaic-style task decomposition, and undiscovered universal jailbreaks. It offers reference material for studying model safety evaluation frameworks and risk controls for coding agents.

## Evidence and limitations

Results are reported by OpenAI and its partners: Cyber Range is an internal benchmark without hardened targets, CVE-Bench covers only web-application vulnerabilities and ran only 34 of 40 tasks, and external evaluator Irregular reported no tasks solved on CyScenarioBench; treating biological and chemical capabilities as High does not demonstrate that the threshold was exceeded, and Apollo's results came from short-horizon sandbox tasks with explicit sabotage objectives rather than establishing covert sabotage capabilities in the real world. The report omits internal details considered unsuitable for public disclosure, and OpenAI stated that it had no conclusive evidence of High cybersecurity capability.

[Source](https://deploymentsafety.openai.com/gpt-5-3-codex/gpt-5-3-codex.pdf)
