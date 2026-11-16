# Google App Maker will be shut down on January 19, 2021 

Source: https://workspaceupdates.googleblog.com/2020/01/app-maker-update.html

### What’s changing

Due to low usage, Google App Maker will be turned down gradually over the course of 2020 and
**officially shut down on January 19, 2021**. Prior to the shutdown, you’ll need to review App Maker usage in your domain and take any necessary action.

See the Additional details section below for a timeline of the shutdown and alternatives you can deploy in your organization.

### Who’s impacted

Admins, end users, and developers
### Why it’s important

As soon as possible, review your organization’s App Maker applications. App creators should review the uses cases listed in the Additional details section below and take action as necessary by the dates listed in the turndown schedule.
### Additional details

**Turndown schedule**

App Maker will be disabled gradually according to the schedule below:

- **Today**, existing apps continue to work. Though App Maker is no longer under active development, the service will continue to be maintained.
- Starting **April 15, 2020**, you will no longer be able to create new App Maker apps. You will still be able to edit and deploy existing apps.
- Starting **January 19, 2021**, existing App Maker apps **will stop working** and you will no longer have access to them. App maker data stored in Cloud SQL will remain unchanged and continue to follow the policies established by your Google Cloud Platform (GCP) account.

**Alternative solutions**

Due to the specific source code used for App Maker, you can’t directly migrate your apps to another platform. Depending on your use case, we recommend the following:

- **If you use App Maker to automate business processes**: Use [AppSheet](https://cloud.google.com/blog/topics/inside-google-cloud/helping-businesses-create-and-extend-applications-without-coding), a new addition to our application development portfolio that has capabilities similar to App Maker. App Maker data is stored in [Cloud SQL](https://cloud.google.com/sql/docs/), and App Sheet supports Cloud SQL databases. This allows you to build an application on the existing database tied to your App Maker app.
- **If you use App Maker to develop apps**: Use [App Engine](https://cloud.google.com/appengine/) to build and deploy applications on a fully managed platform. App Maker data is stored in Cloud SQL, allowing you to build an App Engine application on the existing Cloud SQL database tied to your App Maker app.
- **If you use App Maker for data collection**: Use [Google Forms](https://gsuite.google.com/products/forms/), which has many new features that were not available when App Maker launched.

**Deleting apps**

If you no longer use apps created with App Maker, please follow these steps to fully delete each app:

- (Optional) [Export the app](https://developers.google.com/appmaker/export-delete-apps-data#export_an_app) before deleting to save database information.
- [Delete the app in App Maker](https://support.google.com/a/answer/9389866?ref_topic=7550564)
- [Delete the associated Cloud project.](https://cloud.google.com/resource-manager/docs/creating-managing-projects#shutting_down_projects)

**Data retention**

Your App Maker data belongs to your organization. App Maker user data is stored in CloudSQL and will continue to be retained according to the policies established by your GCP account. Data composing the App Maker app itself can be exported from within the App Maker editor until January 19, 2021.



### Getting started

**Admins**: We recently emailed the primary admin in your domain and provided a CSV file with a list of the App Maker apps being used in your organization. This list includes the application name, creator name, and last modified date for each app. It also contains a link to your Admin console with application-specific usage stats and project information.

**Notify app creators in your domain as necessary of the upcoming shutdown and alternative solutions.**
