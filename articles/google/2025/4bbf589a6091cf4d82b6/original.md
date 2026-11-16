# FINRA Compliance for Google Workspace: Google Drive and Calendar Updates

Source: https://workspaceupdates.googleblog.com/2025/06/google-workspace-finra-compliance-for-google-drive-and-calendar.html

### What’s changing

Today, we [announced Google Workspace support for FINRA compliance](https://workspace.google.com/blog/product-announcements/enabling-finra-compliance-and-enhanced-capabilities), continuing our commitment to meet the unique needs of heavily regulated industry. This includes the preservation of records in a non-rewritable, non-erasable (WORM) format, including support for SEC Rule 17a-4, SEC Rule 18a-6, and CFTC §1.31.

We’re pleased to announce FINRA-compliant solutions for Google Drive and Calendar (complementing our existing FINRA-compliant features for [Gmail](https://support.google.com/a/answer/7276605?hl=en), [Chat](<https://support.google.com/a/answer/10095268?hl=en#:~:text=Google%20Chat.,Click%20Third%2Dparty%20Archiving%20Settings.&text=Check%20Archiving%20enabled.,every%201%2D24%20hours).>), and Meet) that address the critical supervisory, documentation, and surveillance requirements that underpin financial regulations:

For **Google Drive**, super admins can now use Google Workspace’s [Data Export tool](https://support.google.com/a/answer/14339894) and AODocs to create a FINRA-compliant archive of their Google Drive data in a [Google Cloud Storage (GCS) bucket](https://cloud.google.com/storage/docs/buckets). This data can be from specific organizational units (OUs), groups, or users, and filtered by Drive labels.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhQNfoU4t5GHjAT63cDJ7yWMcns7kYCUgxvvuvQ-NuEfNEDga2vl8HrbQ0TgHoIAQZPmqn1SrSr-I0_tEiJMkKARoM_UlYSECox51Z4VRPlIAbPGvsO-JRz-GiV1kBrinQti7estTpODfQ0O_JS3wPe7WfRCZrpTztttqzKi94G-C9_wrqB-71fLDkg-3Q/s16000/8bXKsty6ASuMB24.png)

*When you’re using the Data Export tool, select “FINRA” as your export type*

**Calendar**, super admins and admins with third-party archiving privileges can enable third-party archiving on an OU or group level and specify the email address to which Calendar archives should be sent. The following events will be captured:

- **On the monitored user’s calendar:** all events and their updates, including events modified by another user with the appropriate access to the monitored user's calendar
- **On other calendars that the monitored user can make changes to:** all actions performed by the monitored user

When these actions are performed, an email is sent to the journaling address specified by the admin with the event data, user who performed the action, and time stamp. providing access via SMTP for a third-party service provider to archive and produce the records on demand.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhwi78TRnlBoRm1PsKmoxtR3r_Hgznl3EIzQ5n0gWECkQGsK4M2JRZ7N_Zmq3EGIIMAcsOa64R6wZTNbsTP9qao2AW3ray2jJjb4LXE7VIaGDwDv82d1X5wB2jjlVu16JQymGCqoor8q85TxLVRJQP4wnlqZ2ybZ8oufFSblvloyYtqkEt_qZFjXZ1rbM0/s16000/AWAvTtybnKWfM3W.png)

*Third-party archiving can be enabled in the Admin console by going to Apps > Google Workspace > Settings for Calendar > Third-party Archiving Settings*

### Who’s impacted

Admins

### Why it’s important

These updates are critical for Google Workspace customers operating in the financial services industry on a global scale. For Calendar, archival journaling functionality supports compliance news by ensuring electronic communications are captured and preserved, meeting essential record-keeping standards. For Drive, admins can manage and securely store critical documents at scale. These solutions add to our existing FINRA-compliant features for [Gmail](https://support.google.com/a/answer/7276605?hl=en), [Chat](<https://support.google.com/a/answer/10095268?hl=en#:~:text=Google%20Chat.,Click%20Third%2Dparty%20Archiving%20Settings.&text=Check%20Archiving%20enabled.,every%201%2D24%20hours).>), and Meet (when certain settings are enabled and disabled), providing global communication solutions and cutting edge productivity tools that meet the regulatory needs of customers in the financial services sector.

Additionally, we are proud to announce partnerships with several industry-leading Digital Communications Governance and Archiving (DCGA) vendors: AODocs, Mimecast, Smarsh, and Global Relay. These partners provide vital connectors for our customers, ensuring the compliant flow of Google Workspace data into their trusted archiving solutions. For more information on these partnerships and FINRA compliance for Google Workspace, [visit the Workspace blog](https://workspace.google.com/blog/product-announcements/enabling-finra-compliance-and-enhanced-capabilities).

### Getting started

- **Admins:** Visit the Help Center to read more our [Workspace FINRA configuration guide](https://support.google.com/a/answer/16277120), and to learn more about [integrating Calendar with a third-party archiving solution](https://support.google.com/a/answer/16382591), and [setting up a FINRA compliant data export](https://support.google.com/a/answer/16296916).
- **End users:** There is no end user action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on June 30, 2025

### Availability

- Available for Google Workspace **Enterprise Plus** customers with [Assured Controls and Assured Controls Plu](https://support.google.com/a/answer/13880647)s
