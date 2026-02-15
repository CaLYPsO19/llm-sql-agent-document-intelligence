balance_sheet_schema = """ 
	CREATE TABLE contractor_balance_sheet_data (
    id INT NOT NULL AUTO_INCREMENT,

    brand_id INT,
    dcm_contact_id_contractor INT,
    id_extern_contractor VARCHAR(32) COLLATE utf8mb4_0900_ai_ci,
    contractor_name VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    is_deleted_contractor INT,
    approved_by_dcm_contacts_id_officer INT,
    dcm_hierarchies_id_contractor INT,

    redemption_points DECIMAL(20,2) DEFAULT 0.00,
    miscredit_points DECIMAL(20,2) DEFAULT 0.00,
    expired_points DECIMAL(20,2) DEFAULT 0.00,
    accrual_points DECIMAL(20,2) DEFAULT 0.00,
    recredit_points DECIMAL(20,2) DEFAULT 0.00,
    mis_recredit_points DECIMAL(20,2) DEFAULT 0.00,
    bonus_credit_points DECIMAL(20,2) DEFAULT 0.00,
    total_debit_points DECIMAL(20,2) DEFAULT 0.00,
    total_credit_points DECIMAL(20,2) DEFAULT 0.00,

    dcm_phones_id_contractor INT,
    dcm_phones_number_contractor VARCHAR(15) COLLATE utf8mb4_0900_ai_ci,

    sales_office_id_officer INT,
    sales_office_name_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    sales_office_code_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    sales_unit_id_officer INT,
    sales_unit_name_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    sales_unit_code_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    zone_id_officer INT,
    zone_name_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    dcm_hierarchies_id_officer INT,
    dcm_hierarchies_name_officer_type VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    cog_states_id_officer INT,
    cog_states_name_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    cog_cities_id_officer INT,
    cog_cities_name_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    taluka_id_officer INT,
    taluka_name_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    id_extern_officer VARCHAR(32) COLLATE utf8mb4_0900_ai_ci,
    name_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    officer_phone_number VARCHAR(30) COLLATE utf8mb4_0900_ai_ci,

    username_contractor VARCHAR(32) COLLATE utf8mb4_0900_ai_ci,

    report_fetch_completed_datetime DATETIME,

    sales_office_id_contractor INT,
    sales_office_name_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    sales_office_code_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    sales_unit_id_contractor INT,
    sales_unit_name_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    sales_unit_code_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    zone_id_contractor INT,
    zone_name_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    zcm_state_id_contractor INT,
    zcm_state_name_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    zcm_district_id_contractor INT,
    zcm_district_name_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    taluka_id_contractor INT,
    taluka_name_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    zlm_id_contractor INT,

    report_from_date DATETIME,
    report_till_date DATETIME,

    consider_available_after INT,

    PRIMARY KEY (id),

    INDEX idx_brand_id (brand_id),
    INDEX idx_dcm_contact_contractor (dcm_contact_id_contractor)

) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;
"""