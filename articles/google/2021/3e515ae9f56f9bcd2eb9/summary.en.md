---
article_id: 3e515ae9f56f9bcd2eb9
source_content_hash: 2c468ea244e2d7f18c30db9265620e8272d9c1668f147aa25c27f1f545a363ca
source_summary_hash: 03262e4315477f922a76a51a4f7505190a78a3df86e2dbfb650415b18f7e3732
generated_at: '2026-11-16T12:41:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: users who haven't viewed the file before will have to use a URL containing
  the resource key
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:01+00:00'
  input_hash: 912799f754f48278888da3310b89962c0fbbae5c621af309cdbc503910e138e4
---

# Update to some Google Drive file links, admin decision recommended before July 23, 2021

The blog announced a security update for some Google Drive files that adds a resource key to sharing links. Once applied, users who have not previously viewed a file must use a URL containing the resource key to gain access, while those who have viewed it before or have direct access are unaffected. Admins can use the Alert Center to see how many users, folders, shared drives, and files are affected, and should decide how the update is applied before July 23, 2021. Impacted end users receive email notifications starting July 26, 2021, with until September 13, 2021 to decide how the update applies to their files.

## Practical use

Admins can assess the scope of affected users and files and choose the application method in advance; developers can check that Drive API items with type=domain or type=anyone permissions and withLink=true (v2) or allowFileDiscovery=false (v3) may now require a resource key for access.

## Evidence and limitations

For education customers, end users cannot exclude their files from the update by default; personal account users can opt to remove the update, with a September 13, 2021 deadline; YouTube was rolling out a similar update for unlisted links.

[Source](https://workspaceupdates.googleblog.com/2021/06/drive-file-link-updates.html)
