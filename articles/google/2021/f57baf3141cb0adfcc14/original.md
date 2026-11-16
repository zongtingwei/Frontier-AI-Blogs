# More ways to work with and analyze BigQuery data using Connected Sheets

Source: https://workspaceupdates.googleblog.com/2021/04/more-ways-to-work-with-bigquery-connected-sheets.html

### What’s changing

We’re adding several new features that will give you more ways to work with, display, and organize your BigQuery data when using Connected Sheets. Specifically, the new abilities and improvements are:

- Column stats
- Filter by value
- Calculated fields for pivot tables
- Pivot table grouping
- Slicers

See below for more details on these features. If you’re new to BigQuery and Connected Sheets, check out this [video demo](https://www.youtube.com/watch?v=rkimIhnLKGI).

### Who’s impacted

Admins and End users

### Why you’d use it

**Column stats**

This new feature allows easy access to aggregated insights about the data in any column of your BigQuery table. These insights help you understand the shape of your data and include sum, average, median, unique count, max, min, list of most and least frequent values and distribution of the values in the column.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhpgLPdr0huhnUYeWRa3ymaWeO_yDnr7LONCoQaOAZUlKPYhmNYLLjDlHPj34fpw44M_xpLLuDtIy0SqyFsE3WeZygEbrFDnc7kXnxDw5G2XHADzCBm-CMhhQ5OcdzZZ7e9QhHfrVlKDJw/w400-h381/columnstats.gif)

**Filter by value**

In addition to the ability to filter a column “by condition”, you can now filter a column “by value”. Connected Sheets will retrieve the list of values for any column that you can access for  your analysis. Use the Help Center to learn more about [filtering columns by value when using Connected Sheets](https://support.google.com/docs/answer/9702999?hl=en).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiyQBODdfa_brT56j4zAW-4QUV9dqsk5Y9Krm_CUozZo6Gn4J7fr04B-URfdYmOgP-2XFYMy79AQ7L1vFUrZe63ki_IdGuTMRqftaIj2MjKFYWGrGBtPh8T2WD4fZfRVezieHbGYp1XR30/w251-h400/filterbyvalue.png)

**Calculated fields in pivot tables**

Calculated fields for pivot tables allow for custom aggregation of formulas in pivot table buckets. [Use the Help Center to learn more about how to use calculated fields.](https://support.google.com/docs/answer/9703214#zippy=%2Cadd-a-pivot-table)

**Pivot table grouping**

You can now group numeric values from your source data into buckets of equal size in Connected Sheets pivot tables. This is useful when you’re working with a pivot table with numerous unique values—grouping can better narrow down your data by a minimum, maximum, and interval. [Use the Help Center to learn more about using pivot table grouping in Google Sheets.](https://support.google.com/docs/answer/9703214?hl=en#zippy=%2Cadd-a-pivot-table) 

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEivZKMCOjYoqvMdHP5xHDJ2WKbDTp0z5P20ILp1RyGEdsJ2T9nAsuiK10Yb6jBeJ5oUg64Gfvzkrtzd8S_BGiX3wfThT46kusx2U9R19QmMIoZpyzEYl8lbIM1MnFGtV2QKIJSW6IBC_Dg/w310-h400/Pivot+table+histogram+grouping.png)

**Slicers for Connected Sheets**

You can also use a slicer to filter your Connected Sheets tables, charts, and pivot tables. A slicer is based on a column/field from the BigQuery data source. The slicer influences all the Connected Sheets charts, extracts and pivot tables in the same tab. [Use the Help Center to learn more about using slicers with Connected Sheets.](https://support.google.com/docs/answer/9702999) 

### Additional details

In the coming weeks, we will introduce improvements for scheduled refresh, allowing you to automate refresh at a specified frequency with more granular scheduling options. These options include:

- Hourly refreshes
- Specific start dates
- Frequency options such as every five days, every two months, etc.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh4hW883f8Z_M9XsqCtNJtPliNH9jxF4mD1i7S6FyAk7hNDrDWks6Xv941CUMt07nDp94CE3xNaATvZcGHEGVWlsUXga3w_g1MuRZ_hvowufT11gslr61P8FIx9RKM_aVjPdWbpnjSRIEg/w310-h400/Pivot+table+histogram+grouping.png)

When this feature becomes available, we’ll provide an update on the Workspace Updates Blog.

### Getting started

- **Admins:** Connected Sheets will be **ON** by default. To use it, you must have set up BigQuery for your organization, and users must have access to tables or views in BigQuery. Use our Help Center to learn more about [how to set up Connected Sheets](https://support.google.com/a/answer/9604541).
- **End users:** These features will be available by default. Visit the Help Center to learn more about [analyzing and refreshing BigQuery data in Google Sheets using Connected Sheets](https://support.google.com/docs/answer/9703214#zippy=%2Cadd-a-pivot-table).

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): These features are available now for all users.
- We’ll provide an update when the scheduled refresh improvements become available.

### Availability

- Available to Google Workspace Enterprise Essentials, Enterprise Standard, Enterprise Plus, and Education Plus customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Education Fundamentals, Frontline, and Nonprofits, as well as G Suite Basic and Business customers
