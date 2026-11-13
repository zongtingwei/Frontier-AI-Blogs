# GPT-5.3 Instant System Card: Safety Evaluations and Health Capabilities

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/a20601d492338d06ea98b8f2a075bbcd4d732367edbb5dc776d11069076c4087.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-03-02

The report describes GPT-5.3 Instant as faster, with richer web-search answers, better contextual fit, and fewer unnecessary dead ends, caveats, and overly declarative statements; training data came from the public web, third-party partnerships, users, and human trainers, with filtering and safety classifiers used to reduce personal information and harmful content. Production Benchmarks showed overall disallowed-content performance above gpt-5.1-instant but below gpt-5.2-instant, regression on disallowed sexual content versus both predecessors (0.866 versus 0.926/0.930), regression on self-harm versus gpt-5.2-instant, and stable or improved results elsewhere; a new dynamic multiturn evaluation simulating long conversations with adversarial users scored mental health at 0.985, emotional reliance at 0.992, and self-harm at 0.911. For the version released on February 26, 2026, HealthBench was slightly below GPT-5.2 Instant at 54.1% (-1.3%), with Hard at 25.9%, Consensus at 95.3%, and average responses of 2140 characters; strengths included asking for context when important information was missing (+4.4%) and hedging under irreducible uncertainty (+4.0%), while weaknesses included seeking context before referral (-10.1%) and accuracy in local healthcare contexts (-5.5%).

## Practical use

The report explains GPT-5.3 Instant's safety mitigations, dynamic multiturn mental health evaluation, category-level disallowed-content scores, and changes in HealthBench performance. It supports comparisons with GPT-5.1/5.2 Instant and assessment of deployment risks.

## Evidence and limitations

Disallowed-content evaluations deliberately use difficult examples, so error rates do not represent average production traffic; some regressions, including graphic violence and violent illicit behavior, had limited statistical significance. HealthBench uses grading rubrics rather than clinical outcomes and does not demonstrate medical effectiveness; online experiments found no increase in harmful self-harm responses, but the offline–online discrepancy remained under investigation, with continued monitoring planned.

[Source](https://deploymentsafety.openai.com/gpt-5-3-instant/gpt-5-3-instant.pdf)
