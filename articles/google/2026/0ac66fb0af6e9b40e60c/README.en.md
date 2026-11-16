# Workspace Intelligence Introduces Cross-App Context and Administrator Data-Source Controls

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-22

The blog introduced Workspace Intelligence, which used data from Gmail, Chat, Calendar, and Drive, including Docs, Sheets, and Slides, to provide Gemini with work context and reduce the need to supply background manually with each query. The system was enabled by default, and administrators could disable specific data sources at the domain, organizational-unit, or group level, with no separate end-user setting; disabling a source stopped proactive searches of it, but files or sources explicitly specified in a user’s prompt could still inform the response.

## Practical use

The announcement helped administrators distinguish automatic retrieval scope from the use of materials explicitly supplied by users and configure data-source policies for cross-app AI features.

## Evidence and limitations

Disabling a data source did not completely prevent Gemini from using content from it. Google stated that the system respected existing user access permissions and that data was not used to train generative AI models or for advertising; these were product privacy commitments, without an independent audit in the source. The announcement covered the listed Workspace editions and add-on licenses, with a rollout scheduled to start on April 22, 2026, taking one to three days.

[Source](https://workspaceupdates.googleblog.com/2026/04/introducing-workspace-intelligence-with-admin-controls.html)
