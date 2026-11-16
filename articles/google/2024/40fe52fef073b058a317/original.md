# Table reference improvements in Google Sheets

Source: https://workspaceupdates.googleblog.com/2024/11/table-reference-improvements-in-google-sheets.html

### What’s changing

Since introducing [tables in Google Sheets](http://workspaceupdates.googleblog.com/2024/05/tables-in-google-sheets.html), we’ve made numerous improvements to ensure users are equipped with the tools they need to accelerate spreadsheet building. [Table references](https://support.google.com/docs/answer/14239833?hl=en#:~:text=Table%20references%20are%20a%20special,reference%20cells%20in%20the%20table.), a way to refer to a table or parts of a table in a formula, are just one example of how tables reduce time spent manually formatting data.

Today, we’re excited to announce updates to table references that enhance discoverability and usability. Specifically, users will now see:

- Improved table reference availability, which allows users to reference the items below across both single (e.g., =Table2\[\[#ALL\],\[Column 1\]\]) and multiple columns (e.g., =Table2\[\[#ALL\],\[Column 1\]:\[Column 2\]\] ):
- Full table columns, including column headers, data, and footers (#ALL)
- Table headers (#HEADERS)
- Table footers (#TOTALS)
- Table data, excluding headers and footers (#DATA) ![Improved table reference availability](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi7tR6KMTEhqeN6XRU-sAA6uXlUbM53qAQgoJR2lQnEqBAYaqKz01Jj4vaYYl2YrZhy4JDmksBJA154Zt5xcnnEgCM_9ZZKs7NtPFzGRsykGzSy7koeNgwGQ-BsM8nM-UE03zpo8TRdlXI9yaL52PibHh3ng84RJuF0L4B-TtY52ykQ2o06_hI3i5uZfZY/s16000/Improved%20table%20reference%20availability.png)

- Formula suggestions, which help you identify formulas that could be more robust. For example, if a user types a working formula that overlaps with a table range, a table reference suggestion will show.

![Formula suggestions](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgq499RC_Eyv3zDqAYBBDwJVJpXTqoVAnVVBnaimbsBSciqpRAiFSyH4zJFUF7vBDDQJsTrfXngfz2eYn740Z-RRRs7iuLYep72EUG0LlSNaiY-9hcyzzoyUhD7Cmm-1SH8DFCKkMXhpZrZbuFNdfTd3gfwNWZLy_BRg3JBxVGTZ3rHhaNwQPyk_-IQfwQ/s16000/Formula%20suggestions.png)

- Formula corrections for table references, which show a formula correction with a proper table reference when a formula is written incorrectly.

![Formula corrections](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEieEOI2gU6jLL-aCoR-9_EmrPRNwxgPKpnswdFWSOe6dMwtPmxBkH65fMj9QU1r-zpB2SQtjAZRta6tIJKlwZ804XI0g04xWjVIM1_CxiZltMgagzHYnfvIKol5h6-uFg2hIsr4mrO2-fntX30ConiskgLo8lhZTppMD0y3c2ZjygIHJ8LQcAuG6Fkuvio/s16000/Formula%20corrections.png)

### Getting started

- **Admins:** There is no admin control for this feature.
- **End users:** Visit the Help Center to learn more about [using table references in Google Sheets.](https://support.google.com/docs/answer/15637642) 

### Rollout pace

- [Rapid Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on November 19, 2024
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on December 10, 2024

### Availability

- Available to all Google Workspace customers, Google Workspace Individual subscribers, and users with personal Google accounts
