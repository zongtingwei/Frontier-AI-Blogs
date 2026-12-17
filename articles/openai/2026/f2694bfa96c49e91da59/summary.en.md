---
article_id: f2694bfa96c49e91da59
source_content_hash: 50df8010d44aef030143056380600ef7204a78ed0609632d9657894113e6771b
source_summary_hash: e6cfabd541e9c83eb648b3f3884a56e3f17a5ec9e9d6e84e2674956490efecee
generated_at: '2026-12-17T05:41:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it can find previously unknown security flaws and develop ways to exploit
  them
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:34+00:00'
  input_hash: bba33f4adcd07cf2f585429db7dddda663ceb5162b5f70d9b4cba75cb2759e7d
---

# Path to Astra: Critical Cybersecurity Capability Assessment and Frontier Safeguards

OpenAI's official blog reports that, under its Preparedness Framework, Astra has reached the Critical cybersecurity capability threshold, the first model rated at that level: in evaluations it scored a perfect result on ExploitBench, and in internal benchmarks and expert assessments it found previously unknown vulnerabilities and built usable exploit chains. Alongside the release, OpenAI delayed some development and strengthened safeguards against cyber misuse and unauthorized model behavior, including raising the rate of refusing harmful requests (91.5% versus GPT-5.6 Sol's 59%), alignment training, and chain-of-thought monitoring. Advanced cybersecurity features will initially be available to a small group of testers, then extended to defensive uses via Daybreak Blue.

## Practical use

Readers can learn the specific criteria for designating a model as Critical, the evaluation methods (public and internal benchmarks, expert assessments, honeypot testing), and the layered safety measures taken before release, as well as the false-positive suspensions and review process users may encounter.

## Evidence and limitations

Astra has not yet been formally released, and detailed safety and alignment test results will appear in the system card at launch; some figures (such as the 91.5% refusal rate and honeypot comparisons) come from specific test conditions without production safeguards enabled and do not represent everyday use. Vulnerability disclosure is still ongoing.

[Source](https://openai.com/index/path-to-astra)
