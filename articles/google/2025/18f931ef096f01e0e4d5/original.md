# Set sharing expirations on files and folders in shared drives

Source: https://workspaceupdates.googleblog.com/2025/11/set-sharing-expirations-files-and-folders.html

### What’s changing

We previously [introduced](https://workspaceupdates.googleblog.com/2023/05/set-expirations-for-files-in-shared-google-drives.html) the option to set expirations on files that reside in shared drives using the Google Drive API. Today, we are bringing the ability to **set expiring access for files and folders in shared drives directly from the sharing dialog.** This highly-requested feature brings the ease and security of My Drive access controls into your collaborative shared drives.

### File expirations

You can now set expirations when sharing files in a shared drive. This lets you add an expiration date right in the sharing dialog for temporary collaborators, ensuring access is automatically revoked and eliminating the need for manual cleanup.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiweLoCefZrOIpVFWFC-PxORWBqXZjvVXacczj2z1lwpCFUQGyZaTnA6qBkYLnuaccs0V1SKFdpPjDkMB0lhDey5NA12QPpY-gElqSzNZUcmknsw7HvGkxeG9rZNDmCLIDHiqLE_YZcoLuhioCvOMeljGwOFwejcnZnMuVVA9jq9w_5xvOYwwZcfb8gFDg/s1600/Set%20sharing%20expirations%20on%20files%20and%20folders%20in%20shared%20drives%20-%206623%20-%201.png) | 
| Add expiration while sharing files in shared drives. | 

### Folder expirations

For shared drive folders, you can now apply an expiration date specifically to the Viewer role. This setting is easily accessible in the folder's sharing dialog, helping you automatically remove read-only access when a collaborator's temporary need is finished.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjlQSBB3ki-DYR5QI2Fn2S3toxcy2Nzrm-J3fjebSzA6xBv4nP-hrIC7batVCFNr6iKJSH5Jf60B35ICSV3_NdmdAftfK-Neo1naES3lztDm4Utr1vl-bBzEWbVKzDuqdHMnCQTVClEh3DT-GKqqdkBWukMN_K8IdjiNiSD83itilSaj0pLHDGXzTLgwZY/s1600/Set%20sharing%20expirations%20on%20files%20and%20folders%20in%20shared%20drives%20-%206623%20-%202.png) | 
| Add expiration for Viewer role while sharing folders in shared drives. | 

### Consistent expiration behavior in My Drive

We're standardizing access expiration for files and folders in My Drive. The experience is now consistent with shared drives, making it more predictable for you to know when access will expire.

**Old behavior:**If you granted someone temporary

**Editor**access to a file inside a parent folder they could only view, they would

**lose all access**to the file once their Editor permission expired.

**New behavior:**When their temporary

**Editor**access expires, their permission will

**revert to the access they have on the parent folder**(in this case, Viewer). They will not lose access to the file completely.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9vVlFSQ0ME9txm4lJ1-OP0BGMIG07CyYQFPFH1B_hO0opMXDkKnLnmLvMnXWp1r6p0IcSOpIHhxJd2GOWmyHJnzFyUHKveERTZPUOUeteaLMSL1LFXdVDOSu1HPBE8zhq_Anhyphenhyphen5aYiQyNs_aWtlp2GmFCUjCtiRTlJ5kUX0pTywCoXc5Wpd9c2U7pq2s/s1600/Set%20sharing%20expirations%20on%20files%20and%20folders%20in%20shared%20drives%20-%206623%20-%203.jpg) | 
| Editor access expires, and reverts to Viewer access (user has Viewer access on the parent folder). | 

### Getting started

- **Admins:** There is no admin control for this feature.
- **End users:** This feature will be available by default. Visit the Help Center to learn more about [how to manage expiring access in shared drives](https://support.google.com/drive/answer/2494893?hl=en&co=GENIE.Platform%3DDesktop#zippy=%2Cfind-who-has-a-access-to-a-file%2Crestrict-general-access-for-a-file-or-folder%2Cstop-sharing-a-file-or-folder%2Cdelete-a-shared-file%2Cgive-someone-permissions-to-a-file-for-a-limited-time).

You can only set sharing expirations on Web and Android phones. Expirations cannot be set on iOS devices in My Drive or shared drives.

### Rollout pace

- [Rapid Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on November 4, 2025
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on November 18, 2025

### Availability

Available to Google Workspace:

- Business Starter, Standard, Plus
- Enterprise Starter, Standard, Plus
- Enterprise Essentials, Enterprise Essentials Plus
- Education Standard, Plus
- Nonprofits
- Frontline Starter, Standard, Plus

Also available to:

- Google One AI Premium
- Google AI Pro and Ultra
- Gemini Business, Enterprise\*

\*As of January 15, 2025, we’re no longer offering the Gemini Business and Gemini Enterprise add-ons for sale. [Please refer to this announcement for more details](https://workspaceupdates.googleblog.com/2025/01/expanding-google-ai-to-more-of-google-workspace.html).

### Resources

- Google Help: [Share folders in Google Drive](https://support.google.com/drive/answer/7166529#zippy=%2Cshare-with-specific-people)
- Google Learning Center: [Set an expiration date for file access](https://support.google.com/a/users/answer/13005112#set-expiration-date)
