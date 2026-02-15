few_shots = [
    {
        'Question' : "Count of contractors marked as deleted",
        'SQLQuery' : "SELECT COUNT(DISTINCT dcm_contact_id_contractor) AS deleted_contractor_count FROM contractor_purchase_report_data WHERE is_deleted_contractor = 1; ",
        # 'SQLResult': "Result of the SQL query",
        # 'Answer' : "91"
    },
    {
        'Question' : "Duplicate contractor phone numbers with name",
        'SQLQuery' : "SELECT phone_contractor, GROUP_CONCAT(DISTINCT name_contractor ORDER BY name_contractor SEPARATOR ', ') AS contractor_names FROM contractor_purchase_report_data WHERE phone_contractor IS NOT NULL AND phone_contractor <> '' GROUP BY phone_contractor HAVING COUNT(DISTINCT dcm_contact_id_contractor) > 1 ORDER BY phone_contractor; ",
    },  
]