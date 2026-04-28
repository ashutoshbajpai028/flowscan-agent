graph TD
    master_dashboard["master-dashboard"]
    master_dashboard__view["master-dashboard::view"]
    master_dashboard -->|""| master_dashboard__view
    master_dashboard["master-dashboard"]
    master_dashboard__view_list["master-dashboard::view-list"]
    master_dashboard -->|""| master_dashboard__view_list
    master_dashboard__view["master-dashboard::view"]
    master_dashboard__redirect_gile["master-dashboard::redirect-gile"]
    master_dashboard__view -->|""| master_dashboard__redirect_gile
    master_dashboard__view_list["master-dashboard::view-list"]
    master_dashboard__redirect_gile["master-dashboard::redirect-gile"]
    master_dashboard__view_list -->|""| master_dashboard__redirect_gile
    master_dashboard_reports["master-dashboard-reports"]
    master_dashboard_reports__view["master-dashboard-reports::view"]
    master_dashboard_reports -->|""| master_dashboard_reports__view
    master_dashboard_reports__view["master-dashboard-reports::view"]
    master_dashboard_reports__download_report["master-dashboard-reports::download-report"]
    master_dashboard_reports__view -->|""| master_dashboard_reports__download_report
    master_dashboard_reports__view["master-dashboard-reports::view"]
    master_dashboard_reports__share_report["master-dashboard-reports::share-report"]
    master_dashboard_reports__view -->|""| master_dashboard_reports__share_report
    master_dashboard_reports__view["master-dashboard-reports::view"]
    master_dashboard_reports__delete["master-dashboard-reports::delete"]
    master_dashboard_reports__view -->|""| master_dashboard_reports__delete
    master_dashboard_reports__view["master-dashboard-reports::view"]
    master_dashboard_reports__generate_report["master-dashboard-reports::generate-report"]
    master_dashboard_reports__view -->|""| master_dashboard_reports__generate_report
    master_dashboard_reports__view["master-dashboard-reports::view"]
    master_dashboard_reports__generate_ariflow_report["master-dashboard-reports::generate-ariflow-report"]
    master_dashboard_reports__view -->|""| master_dashboard_reports__generate_ariflow_report
    master_dashboard_reports__generate_report["master-dashboard-reports::generate-report"]
    master_dashboard_reports__download_report["master-dashboard-reports::download-report"]
    master_dashboard_reports__generate_report -->|""| master_dashboard_reports__download_report
    master_dashboard_reports__generate_report["master-dashboard-reports::generate-report"]
    master_dashboard_reports__share_report["master-dashboard-reports::share-report"]
    master_dashboard_reports__generate_report -->|""| master_dashboard_reports__share_report
    master_dashboard_reports__generate_report["master-dashboard-reports::generate-report"]
    master_dashboard_reports__delete["master-dashboard-reports::delete"]
    master_dashboard_reports__generate_report -->|""| master_dashboard_reports__delete
    master_dashboard_reports__generate_ariflow_report["master-dashboard-reports::generate-ariflow-report"]
    master_dashboard_reports__download_report["master-dashboard-reports::download-report"]
    master_dashboard_reports__generate_ariflow_report -->|""| master_dashboard_reports__download_report
    master_dashboard_reports__generate_ariflow_report["master-dashboard-reports::generate-ariflow-report"]
    master_dashboard_reports__share_report["master-dashboard-reports::share-report"]
    master_dashboard_reports__generate_ariflow_report -->|""| master_dashboard_reports__share_report
    master_dashboard_reports__generate_ariflow_report["master-dashboard-reports::generate-ariflow-report"]
    master_dashboard_reports__delete["master-dashboard-reports::delete"]
    master_dashboard_reports__generate_ariflow_report -->|""| master_dashboard_reports__delete
    my_reports["my-reports"]
    my_reports__view["my-reports::view"]
    my_reports -->|""| my_reports__view
    my_reports__view["my-reports::view"]
    my_reports__download_report["my-reports::download-report"]
    my_reports__view -->|""| my_reports__download_report
    my_reports__view["my-reports::view"]
    my_reports__share_report["my-reports::share-report"]
    my_reports__view -->|""| my_reports__share_report
    my_reports__view["my-reports::view"]
    my_reports__delete["my-reports::delete"]
    my_reports__view -->|""| my_reports__delete
    report_templates["report-templates"]
    report_templates__view["report-templates::view"]
    report_templates -->|""| report_templates__view
    report_templates__view["report-templates::view"]
    report_templates__generate_report["report-templates::generate-report"]
    report_templates__view -->|""| report_templates__generate_report
    report_templates__view["report-templates::view"]
    report_templates__generate_ariflow_report["report-templates::generate-ariflow-report"]
    report_templates__view -->|""| report_templates__generate_ariflow_report
    report_templates__view["report-templates::view"]
    report_templates__share_report["report-templates::share-report"]
    report_templates__view -->|""| report_templates__share_report
    report_templates__generate_report["report-templates::generate-report"]
    report_templates__share_report["report-templates::share-report"]
    report_templates__generate_report -->|""| report_templates__share_report
    report_templates__generate_ariflow_report["report-templates::generate-ariflow-report"]
    report_templates__share_report["report-templates::share-report"]
    report_templates__generate_ariflow_report -->|""| report_templates__share_report
    master_transactions_emi_applications["master-transactions-emi-applications"]
    master_transactions_emi_applications__institute_approval["master-transactions-emi-applications::institute-approval"]
    master_transactions_emi_applications -->|""| master_transactions_emi_applications__institute_approval
    master_transactions_emi_products["master-transactions-emi-products"]
    master_transactions_emi_products__view["master-transactions-emi-products::view"]
    master_transactions_emi_products -->|""| master_transactions_emi_products__view
    master_transactions_pg["master-transactions-pg"]
    master_transactions_pg__view["master-transactions-pg::view"]
    master_transactions_pg -->|""| master_transactions_pg__view
    master_transactions_autodebit_registrations["master-transactions-autodebit-registrations"]
    master_transactions_autodebit_registrations__view["master-transactions-autodebit-registrations::view"]
    master_transactions_autodebit_registrations -->|""| master_transactions_autodebit_registrations__view
    master_transactions_autodebit_registrations["master-transactions-autodebit-registrations"]
    master_transactions_autodebit_registrations__view_bank_details["master-transactions-autodebit-registrations::view-bank-details"]
    master_transactions_autodebit_registrations -->|""| master_transactions_autodebit_registrations__view_bank_details
    master_transactions_autodebit_registrations["master-transactions-autodebit-registrations"]
    master_transactions_autodebit_registrations__view_ad_schedule["master-transactions-autodebit-registrations::view-ad-schedule"]
    master_transactions_autodebit_registrations -->|""| master_transactions_autodebit_registrations__view_ad_schedule
    master_transactions_autodebit_transactions["master-transactions-autodebit-transactions"]
    master_transactions_autodebit_transactions__view["master-transactions-autodebit-transactions::view"]
    master_transactions_autodebit_transactions -->|""| master_transactions_autodebit_transactions__view
    master_transactions_autodebit_settlements["master-transactions-autodebit-settlements"]
    master_transactions_autodebit_settlements__view["master-transactions-autodebit-settlements::view"]
    master_transactions_autodebit_settlements -->|""| master_transactions_autodebit_settlements__view
    master_dashboard_simulator["master-dashboard-simulator"]
    master_dashboard_simulator__ran_simulator["master-dashboard-simulator::ran-simulator"]
    master_dashboard_simulator -->|""| master_dashboard_simulator__ran_simulator
    master_dashboard_webhooks["master-dashboard-webhooks"]
    master_dashboard_webhooks__triggered_webhooks_emi["master-dashboard-webhooks::triggered-webhooks-emi"]
    master_dashboard_webhooks -->|""| master_dashboard_webhooks__triggered_webhooks_emi
    master_dashboard_webhooks__triggered_webhooks_emi["master-dashboard-webhooks::triggered-webhooks-emi"]
    master_dashboard_webhooks__triggered_webhooks_pg["master-dashboard-webhooks::triggered-webhooks-pg"]
    master_dashboard_webhooks__triggered_webhooks_emi -->|""| master_dashboard_webhooks__triggered_webhooks_pg
    master_dashboard_webhooks__triggered_webhooks_emi["master-dashboard-webhooks::triggered-webhooks-emi"]
    master_dashboard_webhooks__triggered_webhooks_ad["master-dashboard-webhooks::triggered-webhooks-ad"]
    master_dashboard_webhooks__triggered_webhooks_emi -->|""| master_dashboard_webhooks__triggered_webhooks_ad
    master_dashboard_banks["master-dashboard-banks"]
    master_dashboard_banks__view["master-dashboard-banks::view"]
    master_dashboard_banks -->|""| master_dashboard_banks__view
    master_dashboard_banks__view["master-dashboard-banks::view"]
    master_dashboard_banks__delete["master-dashboard-banks::delete"]
    master_dashboard_banks__view -->|""| master_dashboard_banks__delete
    master_dashboard_banks__view["master-dashboard-banks::view"]
    master_dashboard_banks__edit["master-dashboard-banks::edit"]
    master_dashboard_banks__view -->|""| master_dashboard_banks__edit
    master_dashboard_banks__view["master-dashboard-banks::view"]
    master_dashboard_banks__add_bank["master-dashboard-banks::add-bank"]
    master_dashboard_banks__view -->|""| master_dashboard_banks__add_bank
    master_dashboard_banks__view["master-dashboard-banks::view"]
    master_dashboard_banks__add_bank_institute_mapping["master-dashboard-banks::add_bank_institute_mapping"]
    master_dashboard_banks__view -->|""| master_dashboard_banks__add_bank_institute_mapping
    master_dashboard_banks__view["master-dashboard-banks::view"]
    master_dashboard_banks__delete_bank_institute_mapping["master-dashboard-banks::delete_bank_institute_mapping"]
    master_dashboard_banks__view -->|""| master_dashboard_banks__delete_bank_institute_mapping
    master_dashboard_banks__view["master-dashboard-banks::view"]
    master_dashboard_banks__download_bank_list["master-dashboard-banks::download-bank-list"]
    master_dashboard_banks__view -->|""| master_dashboard_banks__download_bank_list
    master_dashboard_banks__edit["master-dashboard-banks::edit"]
    master_dashboard_banks__delete["master-dashboard-banks::delete"]
    master_dashboard_banks__edit -->|""| master_dashboard_banks__delete
    master_dashboard_banks__edit["master-dashboard-banks::edit"]
    master_dashboard_banks__delete_bank_institute_mapping["master-dashboard-banks::delete_bank_institute_mapping"]
    master_dashboard_banks__edit -->|""| master_dashboard_banks__delete_bank_institute_mapping
    master_dashboard_banks__edit["master-dashboard-banks::edit"]
    master_dashboard_banks__download_bank_list["master-dashboard-banks::download-bank-list"]
    master_dashboard_banks__edit -->|""| master_dashboard_banks__download_bank_list
    master_dashboard_banks__add_bank["master-dashboard-banks::add-bank"]
    master_dashboard_banks__delete["master-dashboard-banks::delete"]
    master_dashboard_banks__add_bank -->|""| master_dashboard_banks__delete
    master_dashboard_banks__add_bank["master-dashboard-banks::add-bank"]
    master_dashboard_banks__delete_bank_institute_mapping["master-dashboard-banks::delete_bank_institute_mapping"]
    master_dashboard_banks__add_bank -->|""| master_dashboard_banks__delete_bank_institute_mapping
    master_dashboard_banks__add_bank["master-dashboard-banks::add-bank"]
    master_dashboard_banks__download_bank_list["master-dashboard-banks::download-bank-list"]
    master_dashboard_banks__add_bank -->|""| master_dashboard_banks__download_bank_list
    master_dashboard_banks__add_bank_institute_mapping["master-dashboard-banks::add_bank_institute_mapping"]
    master_dashboard_banks__delete["master-dashboard-banks::delete"]
    master_dashboard_banks__add_bank_institute_mapping -->|""| master_dashboard_banks__delete
    master_dashboard_banks__add_bank_institute_mapping["master-dashboard-banks::add_bank_institute_mapping"]
    master_dashboard_banks__delete_bank_institute_mapping["master-dashboard-banks::delete_bank_institute_mapping"]
    master_dashboard_banks__add_bank_institute_mapping -->|""| master_dashboard_banks__delete_bank_institute_mapping
    master_dashboard_banks__add_bank_institute_mapping["master-dashboard-banks::add_bank_institute_mapping"]
    master_dashboard_banks__download_bank_list["master-dashboard-banks::download-bank-list"]
    master_dashboard_banks__add_bank_institute_mapping -->|""| master_dashboard_banks__download_bank_list
    master_dashboard_fee_details["master-dashboard-fee-details"]
    master_dashboard_fee_details__view["master-dashboard-fee-details::view"]
    master_dashboard_fee_details -->|""| master_dashboard_fee_details__view
    master_dashboard_fee_details["master-dashboard-fee-details"]
    master_dashboard_fee_details__view_qr["master-dashboard-fee-details::view-qr"]
    master_dashboard_fee_details -->|""| master_dashboard_fee_details__view_qr
    master_dashboard_fee_details__view["master-dashboard-fee-details::view"]
    master_dashboard_fee_details__delete["master-dashboard-fee-details::delete"]
    master_dashboard_fee_details__view -->|""| master_dashboard_fee_details__delete
    master_dashboard_fee_details__view_qr["master-dashboard-fee-details::view-qr"]
    master_dashboard_fee_details__delete["master-dashboard-fee-details::delete"]
    master_dashboard_fee_details__view_qr -->|""| master_dashboard_fee_details__delete
    master_dashboard_fee_headers["master-dashboard-fee-headers"]
    master_dashboard_fee_headers__view["master-dashboard-fee-headers::view"]
    master_dashboard_fee_headers -->|""| master_dashboard_fee_headers__view
    master_dashboard_fee_headers__view["master-dashboard-fee-headers::view"]
    master_dashboard_fee_headers__delete["master-dashboard-fee-headers::delete"]
    master_dashboard_fee_headers__view -->|""| master_dashboard_fee_headers__delete
    master_dashboard_fee_headers__view["master-dashboard-fee-headers::view"]
    master_dashboard_fee_headers__create["master-dashboard-fee-headers::create"]
    master_dashboard_fee_headers__view -->|""| master_dashboard_fee_headers__create
    master_dashboard_fee_headers__view["master-dashboard-fee-headers::view"]
    master_dashboard_fee_headers__edit["master-dashboard-fee-headers::edit"]
    master_dashboard_fee_headers__view -->|""| master_dashboard_fee_headers__edit
    master_dashboard_fee_headers__create["master-dashboard-fee-headers::create"]
    master_dashboard_fee_headers__delete["master-dashboard-fee-headers::delete"]
    master_dashboard_fee_headers__create -->|""| master_dashboard_fee_headers__delete
    master_dashboard_fee_headers__edit["master-dashboard-fee-headers::edit"]
    master_dashboard_fee_headers__delete["master-dashboard-fee-headers::delete"]
    master_dashboard_fee_headers__edit -->|""| master_dashboard_fee_headers__delete
    master_dashboard_support["master-dashboard-support"]
    master_dashboard_support__raise_request["master-dashboard-support::raise-request"]
    master_dashboard_support -->|""| master_dashboard_support__raise_request