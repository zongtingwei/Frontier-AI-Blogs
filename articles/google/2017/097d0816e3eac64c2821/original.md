# Committed to storage APIs, retiring Realtime API

Source: https://workspaceupdates.googleblog.com/2017/11/committed-to-storage-apis-retiring.html

*(Cross-posted from the[G Suite Developers Blog](https://gsuite-developers.googleblog.com/2017/11/committed-to-storage-apis-retiring.html))*

Posted by Paul McReynolds, Product Manager, G Suite Developer Platform

We

[launched](https://gsuite-developers.googleblog.com/2013/03/build-collaborative-apps-with-google.html)Google Realtime API in 2013 to help developers build collaborative apps using familiar JSON-based data models, while leaving the complexities of real-time synchronization to the API. Since then, we've developed other fast, flexible cloud-based storage solutions like

[Google Cloud SQL](https://cloud.google.com/sql/)and

[Google Cloud Firestore](https://firebase.google.com/docs/firestore/). As a result, we’ve decided to deprecate

[Realtime API](https://developers.google.com/google-apps/realtime/overview)in favor of these new, powerful solutions.

We’re investing heavily in Google Cloud Platform, as well as

[Firebase](https://firebase.google.com/)—our mobile development platform—to help developers build scalable, performant applications. While these solutions aren't a direct analog to the Drive Realtime API, we're confident they can meet most of your needs:

- [Google Cloud SQL](https://cloud.google.com/sql/): Fully-managed database service that makes it easy to set up, maintain, manage, and administer your relational PostgreSQL and MySQL databases in the cloud.
- [Firebase Realtime Database](https://firebase.google.com/products/realtime-database/): Cloud-hosted NoSQL database that lets you store and sync data between your users in real-time.
- [Google Cloud Firestore](https://firebase.google.com/docs/firestore/): We recently [announced](https://firebase.googleblog.com/2017/10/introducing-cloud-firestore.html) Cloud Firestore to help developers build responsive apps that work regardless of network latency or Internet connectivity. If you're curious about Firebase Realtime Database vs. Cloud Firestore, we've got you [covered](https://firebase.googleblog.com/2017/10/cloud-firestore-for-rtdb-developers.html).

Existing Realtime API client applications will continue to work normally until

**December 11, 2018**, but we are no longer accepting new clients of the API. After the API is decommissioned, to facilitate migration, we will continue to provide a mechanism for applications to access document contents as JSON.

**More specific deprecation timelines**

We know developers and partners have come to rely on Realtime API and that migration may be a significant effort. We hope that the deprecation timelines summarized below allow for a smooth transition.

- November 28, 2017: Realtime API is no longer available for new projects.\*
- December 11, 2018: Realtime API documents become read-only, and attempts to modify document contents using the API fail.
- January 15, 2019: Realtime API is shut down, but a JSON export API remains available.

*\*Projects which accessed the Realtime API prior to November 28, 2017, will continue to function as before. All other projects, including new projects, will be blocked from accessing the Realtime API.*

**Migration tips**

Applications using the Realtime API will need to migrate to another data store. Our

[migration guide](https://developers.google.com/google-apps/realtime/migration)provides instructions on how to export Realtime document data and also how that data can be imported into Google Cloud Firestore. After Realtime API is shut down, we will continue to provide a means for exporting Realtime document contents as JSON.


**Additional information and support**

You can read more about the deprecation in our

[documentation](https://developers.google.com/google-apps/realtime/deprecation). If you have questions that aren’t answered there, see the

[support page](https://developers.google.com/google-apps/realtime/support)for how to get help.

[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
