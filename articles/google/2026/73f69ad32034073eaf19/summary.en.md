---
article_id: 73f69ad32034073eaf19
source_content_hash: 3d5a4c8ec57b81b24dcd0384f9362ab2bf404405ac47a58d6ee2de783801510d
source_summary_hash: e97c5f5f590bd6d0bf2fb7f37c343d9bb04343b25b399505d35aa3e0f9e791c0
generated_at: '2026-11-16T11:31:15+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This feature allows for the detection of sensitive data that appears
  within a specified distance
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:16+00:00'
  input_hash: 5b0b7b0e2f5cefc0675a0f81750e2895dfc9b4b664a067d1bb729e9d5d9e48dc
---

# DLP rules for file attachments and proximity matching reach general availability

The blog announced general availability of DLP rules for non-Workspace file attachments and associated proximity conditions, supporting matches on filenames, extensions, common or custom MIME types, and system file categories, with attachment scanning in Gmail, Drive, and Chat. Administrators could also combine predefined data types, regular expressions, or word lists with a maximum matching distance of 1,000 characters, such as identifying a bank account number within 100 characters of a routing number. Google stated that contextual matching could help reduce false positives.

## Practical use

These capabilities support restricting the sharing of specific file formats or using distances between sensitive fields to build more targeted financial information protection rules.

## Evidence and limitations

Reduced false positives were described as a product benefit without a quantitative evaluation. Administrators configured the feature, which had no end-user setting. Eligible editions were Enterprise Standard/Plus, Education Fundamentals/Standard/Plus, Enterprise Essentials, and Frontline Standard/Plus. Gradual rollout began May 27, 2026, with up to 15 days for visibility.

[Source](https://workspaceupdates.googleblog.com/2026/06/new-data-loss-prevention-capabilities-for-file-attachments-and-proximity-conditions-are-generally-available.html)
