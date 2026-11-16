---
article_id: 28cc5b7b0dbd166eceb9
source_content_hash: e10e281ab0d4362ecfce494a2f7689f66ecee4eeebdb129f663befef5f428dde
source_summary_hash: a447d882e49804f71ccde540968ed91d129b57cd389d4b97ba5d92e83611a8de
generated_at: '2026-11-16T12:44:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: will discontinue support for Google Apps Lookup
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:31+00:00'
  input_hash: cf00c1f4cc337f25f2b257c56e8f9a8625f68a75a475eda91d752826c203501b
---

# Google Apps Lookup Support Ending September 26, 2016

Google announced it would discontinue support for Google Apps Lookup—used to view the Global Directory on Android 2.1 (Eclair) through 2.3 (Gingerbread) devices—effective September 26, 2016; newer Android versions include Global Directory lookup in the native contacts app. Users who installed the app beforehand could keep using it, but functionality was not guaranteed beyond that date, and the app would be removed from Google Play. Admins were advised to identify affected users and help them upgrade Android or find alternatives.

## Practical use

Admins can identify users still on Android 2.1–2.3 using the "os:android" search operator (Android 2.1 devices cannot be searched in the console) and plan upgrades or alternative apps.

## Evidence and limitations

A retirement announcement from that time; Android 2.1 devices could not be identified via the Admin console due to lack of Device Policy, and app functionality was not guaranteed after the cutoff date.

[Source](https://workspaceupdates.googleblog.com/2016/06/support-for-google-apps-lookup-on.html)
