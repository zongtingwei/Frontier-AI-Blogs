# Google Announces Deprecation of Realtime API with Specific Decommission Timeline

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-11-28

The G Suite official blog announces the deprecation of Google Realtime API, launched in 2013, in favor of storage solutions such as Cloud SQL, Firebase Realtime Database, and Cloud Firestore. The blog gives a concrete timeline: from November 28, 2017 the API is unavailable to new projects, documents become read-only on December 11, 2018, and the API shuts down on January 15, 2019 while a JSON export mechanism remains.

## Practical use

Helps developers using the Realtime API understand exact deprecation milestones; a migration guide explains how to export Realtime document data and import it into Cloud Firestore, useful for planning storage migration of collaborative apps.

## Evidence and limitations

Content reflects the 2017 decision; API status and alternatives are as described at that time. The alternatives are not a direct analog to the Realtime API, and migration effort must be assessed by each team.

[Source](https://workspaceupdates.googleblog.com/2017/11/committed-to-storage-apis-retiring.html)
