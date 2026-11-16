# Create and manage grading periods using the Google Classroom API

Source: https://workspaceupdates.googleblog.com/2025/04/create-and-manage-grading-periods-using-google-classroom-api.html

### What’s changing

[Last year](http://workspaceupdates.googleblog.com/2024/06/grading-periods-api-for-google-classroom.html), we introduced the availability of

[grading periods endpoints](https://developers.google.com/classroom/grading-periods/manage-grading-periods)as part of the Google Classroom API through the

[Google Workspace Developer Preview Program](https://developers.google.com/workspace/preview). Today, we’re excited to announce the general availability of this feature, which will enable developers to:

- Create, modify, and delete grading periods in courses
- Read grading periods in courses
- Reference and set grading periods on [CourseWork resources](https://developers.google.com/classroom/reference/rest/v1/courses.courseWork)
- Apply grading period settings to existing CourseWork items

### Who’s impacted

Developers

### Why you’d use it

The new grading periods endpoints allow developers to create, modify, and read grading periods in Classroom on behalf of administrators and teachers.

### Getting started

- **Admins**: The Classroom API provides a RESTful interface for you to manage courses and rosters in Google Classroom. Learn more about the [Classroom API overview.](https://developers.google.com/classroom/guides/get-started)
- **Developers**:
- Application developers can use the Classroom API to integrate their apps with Classroom. These apps need to use OAuth 2.0 to request permission to view classes and rosters from teachers. [Admins can restrict](https://support.google.com/edu/classroom/answer/6250906) whether teachers and students in their domain can authorize apps to access their Google Classroom data.
- All API and Classroom share button integrations should follow the [Classroom brand guidelines.](https://developers.google.com/classroom/brand)

### Rollout pace

- This feature is available now.

### Availability

- A Google Workspace for Education Plus license is required to access this feature for both education leaders and educators. Learn more about [licensing requirements.](https://developers.google.com/classroom/grading-periods/manage-grading-periods#licensing_requirements)
