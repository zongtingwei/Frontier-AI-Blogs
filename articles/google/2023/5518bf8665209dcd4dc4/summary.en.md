---
article_id: 5518bf8665209dcd4dc4
source_content_hash: 68de355892cb93bb44d0c4aa2582a32b39f97d97c9d7fc63ef413f7d83df44cb
source_summary_hash: dc026e1755cdb84e8f264cc61511bd1c37e9cdc0950fff859be31534003f54d2
generated_at: '2026-11-16T11:43:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Developers can use the API to read and write this information and synchronize
  users’ availability with external systems
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:15+00:00'
  input_hash: cbdeeed7d1803a8ef47cb7058a432d24ab51c7a68b62ed83b7d2503639066fd2
---

# Read and Write Out of Office and Focus Time Events Using the Calendar API

The Google Calendar API expanded read and write support for Out of Office and Focus Time events, allowing developers to synchronize availability with external systems. Examples include creating Out of Office entries from vacation requests and blocking Focus Time for training. The API also supports selecting event types and setting features such as automatic meeting declines and do-not-disturb status; updated responses include full properties and the actual user as organizer.

## Practical use

Organizations can connect HR, training, workplace, and calendar systems while reducing duplicate manual entry.

## Evidence and limitations

Developers must use eventType to distinguish regular, Out of Office, Focus Time, and Working Location events and review assumptions based on previous response values. Out of Office and Focus Time support different Workspace editions, as listed in the blog.

[Source](https://workspaceupdates.googleblog.com/2023/11/calendar-api-read-write-out-of-office-and-focus-time-events.html)
