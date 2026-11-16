# Lock files via the Google Drive API to prevent content edits

Source: https://workspaceupdates.googleblog.com/2020/10/lock-files-using-the-google-drive-api.html

### What’s changing

You can now add and remove content restrictions via the Drive API. By using the new [ContentRestriction API](https://developers.google.com/drive/api/v3/reference/files#contentRestrictions), any file type in Drive can be “locked,” preventing changes to the item’s content, title, and comments.

Content restrictions can be added or removed via the API and removed via Google Drive on the web by any user who has at least editor access level for the item.

Learn more about the new API functions in this [Drive ContentRestriction (Locking) API documentation](https://docs.google.com/document/d/1PoE922Ozgdn7wSOg7j4S8U84FK3y9aLxyt12bNcdQ-4/edit#heading=h.kzc876ui7hr3).

### Who’s impacted

Admins, end users, and developers

### Why you’d use it

While Google Drive’s collaborative editing and commenting features are often helpful and beneficial, sometimes it’s important to know that changes are not being made to a document. Locking a file with the ContentRestriction API can help accomplish this, and could be used to:

- Lock authoritative versions of documents to create “official” or “final” documents for record keeping.
- Prevent changes to documents that are involved in a workflow, automation, or business process.
- Freezing activity on a document for a period of reviews or audits.

### Getting started

- **Admins and developers:** Admins and developers with editor content access level and up and can use the API. See the [Google Drive API documentation](https://developers.google.com/drive/api/v3/reference/files#contentRestrictions) and our [getting started guide (with examples)](https://docs.google.com/document/d/1PoE922Ozgdn7wSOg7j4S8U84FK3y9aLxyt12bNcdQ-4/edit#heading=h.kzc876ui7hr3) to learn more.
- **End users:** End users with editor content access level and up and can use the API. See the [Google Drive API documentation](https://developers.google.com/drive/api/v3/reference/files#contentRestrictions) and our [getting started guide (with examples)](https://docs.google.com/document/d/1PoE922Ozgdn7wSOg7j4S8U84FK3y9aLxyt12bNcdQ-4/edit#heading=h.kzc876ui7hr3) to learn more.

### Rollout pace

- This feature is available now for all users.

### Availability

- Available to Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, and Enterprise Plus, as well as G Suite Basic, Business, Education, Enterprise for Education, and Nonprofits customers

### Resources

### Roadmap

- This feature was listed as an [upcoming release](https://support.google.com/a/table/7539891).
