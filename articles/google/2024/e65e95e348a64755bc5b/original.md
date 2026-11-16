# Create and manage rubrics using the Google Classroom API

Source: https://workspaceupdates.googleblog.com/2024/12/create-and-manage-rubrics-using-google-classroom-api.html

### What’s changing

The [Google Classroom API](https://developers.google.com/classroom/guides/get-started) enables third-party developers to manage classes, rosters, invitations and more in Google Classroom. Since 2019, teachers have been able to [create or reuse a rubric for an assignment](https://support.google.com/edu/classroom/answer/9335069?hl=en&co=GENIE.Platform%3DDesktop), however this capability did not previously exist in the Classroom API. To improve upon this experience, we’re excited to announce that developers can now manage assignment rubrics via the [Classroom API](https://developers.google.com/classroom/reference/rest).

More specifically, developers can read and write rubrics using the API, and also see student submission scores broken down by the corresponding rubric criteria, rather than just accessing the total score, enabling deeper insights into student performance.

![Create and manage rubrics using the Google Classroom API](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgVPvUhAgtfvT0RZ2-bbEPm1GU57RwjqrPOPOuCkdg2V56xiS04KrD5-0IC0CAqzk_owL8QGPYm1cE0gXzt1aXJEul1N33pQt2hOLpTdiWbzFKa6-DnQCPUaHiqrsPZy7E48vh0COh4RALKMeBrX9qVcCj9WMvBby7TdO-okNZ6u0zEAjCQ717uLTpFlj8/s16000/Create%20and%20manage%20rubrics%20using%20the%20Google%20Classroom%20API.png)

### Who’s impacted

Admins and developers

### Why it’s important

This update enables developers to create and manage rubrics on behalf of teachers at scale, and retrieve rubric-based grades to support more holistic student performance insights.

### Getting started

- **Admins:** The Classroom API provides a RESTful interface for you to manage courses and rosters in Google Classroom. Learn more about the [Classroom API overview.](https://developers.google.com/classroom/guides/get-started) 
- **Developers:**
-  
Visit the following developer resource to learn more about [getting started with rubrics](https://developers.google.com/classroom/rubrics/getting-started), the [general structure](<https://support.google.com/edu/classroom/answer/9335069?co=GENIEPlatform%3DDesktop#zippy=%2Cdelete-an-assignments-rubric%2Cedit-an-assignments-rubric%2Cshare-rubrics-with-export-and-import%2Csee-an-assignments-rubric%2Cadd-a-rubric-to-an-existing-assignment%2Creuse-a-rubric%2Ccreate-a-rubric%2Crubric-overview)>) of a rubric and how [rubric grading](https://support.google.com/edu/classroom/answer/9335428?ref_topic=11599451&sjid=7396534141168895349-NA) is done in the Classroom UI.
- As part of this change, the [Eligibility API](https://developers.google.com/classroom/guides/key-concepts/user-eligibility) has been extended to enable developers to determine which users are able to take advantage of the new rubrics endpoints.

### Rollout pace

- Available now.

### Availability

Available for Google Workspace:

- **Education** Plus
