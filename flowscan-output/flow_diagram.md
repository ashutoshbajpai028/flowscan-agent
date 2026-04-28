graph TD
    Master_Dashboard["Master Dashboard"]
    Master_Dashboard_Banks["Master Dashboard Banks"]
    Master_Dashboard -->|"click Master Dashboard Banks"| Master_Dashboard_Banks
    Master_Dashboard["Master Dashboard"]
    Master_Dashboard_Reports["Master Dashboard Reports"]
    Master_Dashboard -->|"click Master Dashboard Reports"| Master_Dashboard_Reports
    Master_Dashboard["Master Dashboard"]
    Master_Dashboard_Webhooks["Master Dashboard Webhooks"]
    Master_Dashboard -->|"click Master Dashboard Webhooks"| Master_Dashboard_Webhooks
    Master_Dashboard["Master Dashboard"]
    Master_Dashboard_Support["Master Dashboard Support"]
    Master_Dashboard -->|"click Master Dashboard Support"| Master_Dashboard_Support
    Master_Dashboard_Banks["Master Dashboard Banks"]
    Edit_Bank_modal["Edit Bank modal"]
    Master_Dashboard_Banks -->|"edit"| Edit_Bank_modal
    Master_Dashboard_Reports["Master Dashboard Reports"]
    Report_Generation_started["Report Generation started"]
    Master_Dashboard_Reports -->|"generate-report"| Report_Generation_started
    Master_Dashboard_Reports["Master Dashboard Reports"]
    Report_downloaded["Report downloaded"]
    Master_Dashboard_Reports -->|"download-report"| Report_downloaded