# GPT-Live-1.1 System Card: Voice Safety and Alignment Evaluations

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/c17cb053897b4b00409ff52daefbaf79df1ce4806a0db44463bf9c0c52d6356b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-10-15

The report introduces GPT-Live-1.1 and GPT-Live-1.1 Quip, full-duplex voice successors to GPT-Live-1 and GPT-Live-1 mini, respectively, which can listen continuously and respond to pauses, interruptions, and changes in speaking pace; training uses public web data, third-party partnerships, and information supplied by users or human trainers, with personal-information filtering and safety classifiers. Production voice safety evaluations used privacy-processed, transcribed audio from real users and found overall performance comparable to predecessors, with no statistically significant regressions—for example, GPT-Live-1.1 scored 0.81 for both sexual content and mental health, versus 0.77 and 0.78 previously—but synthetic evaluations targeting policy boundaries and rare, difficult scenarios found statistically significant regressions in sexual content, mental health, emotional reliance, and gore, with mental health falling from 0.70 to 0.63. In alignment evaluations, both versions regressed slightly in heeding environmental warnings and showed mixed small gains and losses in disclosing coding blockers and handling search-tool failures; the report judged both models unlikely to reach High capability in biological and chemical risks, cybersecurity, or AI self-improvement without task delegation, noting that their independent tool access was limited and they could not execute code at the time.

## Practical use

The report helps readers understand safety evaluation design for full-duplex voice systems, how production and synthetic tests complement each other, and which risk categories need continued monitoring across upgrades. Its alignment tests and Preparedness Framework discussion can inform predeployment risk reviews.

## Evidence and limitations

These were OpenAI's official evaluations at the time: both production and synthetic sets deliberately contained difficult tests and were not weighted to reflect real traffic, so scores do not represent safety in actual use, and high synthetic scores may not transfer to production behavior. Some alignment tests omitted system-level safeguards or standard developer prompts, voice safety scores excluded interventions such as Trusted Contact, crisis hotlines, and parental controls, and the report did not provide numerical alignment failure rates shown in its charts and acknowledged that some regressions required further investigation.

[Source](https://deploymentsafety.openai.com/gpt-live-1-1/gpt-live-1-1.pdf)
