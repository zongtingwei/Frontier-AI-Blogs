# Grading periods API for Google Classroom is now available in Developer Preview

Source: https://workspaceupdates.googleblog.com/2024/06/grading-periods-api-for-google-classroom.html

### What’s changing

[Last year](http://workspaceupdates.googleblog.com/2023/05/grading-periods-google-classroom.html), we introduced grading periods, an option that allows administrators and teachers to define and apply grading periods segmented from the entire school year to their Google Classroom assignments.

Today, we’re excited to announce [grading period endpoints](https://developers.google.com/classroom/grading-periods/access-gp-api) and capabilities in the [Classroom API](https://support.google.com/edu/classroom/answer/6253304?hl=en#zippy=), available through the [Google Workspace Developer Preview Program](https://developers.google.com/workspace/preview). Specifically, developers can now:

- Create, modify, and delete grading periods on courses
- Read grading periods on courses
- Reference and set/read grading periods on [CourseWork resources](https://www.google.com/url?q=https://developers.google.com/classroom/reference/rest/v1/courses.courseWork&sa=D&source=docs&ust=1719336277410118&usg=AOvVaw3n0T6PpMTAJbyZr1K8pjNR)
- Apply grading period settings to existing coursework items

### Who’s impacted

Developers

### Why you’d use it

The new grading periods endpoints allows developers to create, modify, and read grading periods in Classroom on behalf of administrators and teachers.

### Getting started

- **Admins:** The Classroom API provides a RESTful interface for you to manage courses and rosters in Google Classroom. Learn more about the [Classroom API overview.](https://developers.google.com/classroom/guides/get-started) 
- **Developers:** 
- To use the grading periods API, developers can apply for access through our [Google Workspace Developer Preview Program.](https://developers.google.com/workspace/preview) 
- Application developers can use the Classroom API to integrate their apps with Classroom. These apps need to use OAuth 2.0 to request permission to view classes and rosters from teachers. [Admins can restrict](https://support.google.com/edu/classroom/answer/6250906) whether teachers and students in their domain can authorize apps to access their Google Classroom data.
- All API and Classroom share button integrations should follow the [Classroom brand guidelines.](https://developers.google.com/classroom/brand) 

### Rollout pace

- This is available now through the [Google Workspace Developer Preview Program](https://developers.google.com/workspace/preview) 

### Availability

Available for Google Workspace:

- **Education** Plus
