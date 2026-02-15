enrollment_report_schema = """
	CREATE TABLE contractor_enrolment_report_data_backup (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT,

    brand_id INT DEFAULT 2,
    dcm_contacts_id_contractor INT NOT NULL,
    dcm_hierarchies_id_contractor INT NOT NULL,

    contractor_name VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    id_extern01_contractor VARCHAR(32) COLLATE utf8mb4_0900_ai_ci,

    phone_id_contractor INT,
    phone_number_contractor VARCHAR(15) COLLATE utf8mb4_0900_ai_ci,

    address_id_contractor INT,
    addr_line1_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    addr_line2_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    addr_line3_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    addr_post_code_contractor VARCHAR(10) COLLATE utf8mb4_0900_ai_ci,

    district_name_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    district_id_contractor INT,
    state_id_contractor INT,
    state_name_contractor VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    dob_contractor DATE,
    contractors_marital_status VARCHAR(32) COLLATE utf8mb4_0900_ai_ci,
    contractors_spouse_name VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    contractors_spouse_birthday VARCHAR(15) COLLATE utf8mb4_0900_ai_ci,
    contractors_anniversary VARCHAR(15) COLLATE utf8mb4_0900_ai_ci,

    create_date_contractor DATETIME,
    last_update_date_contractor DATETIME,
    is_deleted_contractor TINYINT,
    gender_contractor CHAR(1) COLLATE utf8mb4_0900_ai_ci,

    enrollment_date_contractor DATETIME,
    enrolment_year VARCHAR(6) COLLATE utf8mb4_0900_ai_ci,
    enrolment_month VARCHAR(3) COLLATE utf8mb4_0900_ai_ci,

    contractor_verified_by_id INT,
    contractor_created_by_id INT,
    contractor_approved_by_id INT,
    contractor_is_approved CHAR(1) COLLATE utf8mb4_0900_ai_ci,

    contractor_email VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    credit_reward_points DECIMAL(20,2),
    credit_till_date DATETIME,
    credit_max_created_at DATETIME,
    credit_reward_point_comment VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    debit_reward_points DECIMAL(20,2),
    verified_sale_count INT,
    verified_sale_latest_date DATETIME,
    verification_status_sale_based VARCHAR(32) COLLATE utf8mb4_0900_ai_ci,

    sales_office_id INT,
    sales_office_name VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    sales_office_code VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    sales_unit_id INT,
    sales_unit_name VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    sales_unit_code VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    zone_id INT,
    zone_name VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    officer_hierarchy_id INT,
    officer_hierarchy_name VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    state_id_officer INT,
    state_name_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    district_id_officer INT,
    district_name_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    taluka_id_officer INT,
    taluka_name_officer VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,

    id_extern_officer VARCHAR(32) COLLATE utf8mb4_0900_ai_ci,
    officer_name VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    officer_phone_number VARCHAR(30) COLLATE utf8mb4_0900_ai_ci,

    contractor_parents VARCHAR(512) COLLATE utf8mb4_0900_ai_ci,
    document_list VARCHAR(512) COLLATE utf8mb4_0900_ai_ci,

    tier_id INT,
    tier_name VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    sale_based_active_status_contractor VARCHAR(32) COLLATE utf8mb4_0900_ai_ci,

    report_run_at DATETIME,

    default_parent_dealer_id INT,
    default_parent_dealer_id_extern01 VARCHAR(32) COLLATE utf8mb4_0900_ai_ci,
    default_parent_dealer_name VARCHAR(128) COLLATE utf8mb4_0900_ai_ci,

    contractor_approved_at DATETIME,

    associated_officer_id INT,
    associated_officer_external_id VARCHAR(30) COLLATE utf8mb4_0900_ai_ci,
    associated_officer_name VARCHAR(255) COLLATE utf8mb4_0900_ai_ci,
    associated_officer_mobile_no VARCHAR(30) COLLATE utf8mb4_0900_ai_ci,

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

    business_global_status VARCHAR(128) COLLATE utf8mb4_0900_ai_ci,

    PRIMARY KEY (id),
    INDEX idx_zlm_id (zlm_id_contractor),
    INDEX idx_dcm_contact (dcm_contacts_id_contractor),
    INDEX idx_sales_unit (sales_unit_id),
    INDEX idx_sales_office (sales_office_id)

) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;
"""