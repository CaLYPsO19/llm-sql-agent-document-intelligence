schema = """
	CREATE TABLE contractor_purchase_report_data (
		id INTEGER UNSIGNED NOT NULL, 
		dcm_sale_data_id INTEGER NOT NULL, 
		dcm_contact_id_contractor INTEGER NOT NULL, 
		id_extern01_contractor VARCHAR(32), 
		name_contractor VARCHAR(255), 
		dcm_hierarchies_id_purchaser INTEGER, 
		hierarchy_name_purchaser VARCHAR(255), 
		dcm_contact_id_sale_verifier INTEGER, 
		phone_contractor VARCHAR(15), 
		purchased_product_id INTEGER, 
		purchased_product_name VARCHAR(128), 
		purchased_product_category_name VARCHAR(128), 
		purchased_qty DECIMAL(20, 4), 
		purchased_qty_mt DECIMAL(20, 4) DEFAULT '0.0000', 
		product_unit VARCHAR(32), 
		product_unit_price INTEGER, 
		purchase_date DATE, 
		dcm_contact_id_product_purchased_from INTEGER, 
		id_extern01_seller_code VARCHAR(32), 
		purchased_from_seller_name VARCHAR(255), 
		purchased_from_seller_phone VARCHAR(15), 
		purchase_registered_on DATETIME, 
		purchase_month CHAR(3), 
		purchase_year INTEGER, 
		purchase_status VARCHAR(32), 
		customer_name VARCHAR(255), 
		customer_mobile VARCHAR(15), 
		dcm_contact_id_officer INTEGER, 
		officer_name VARCHAR(255), 
		officer_phone_number VARCHAR(30), 
		id_extern01_officer_emp_code VARCHAR(32), 
		officer_district_id INTEGER, 
		officer_district_name VARCHAR(255), 
		officer_state_id INTEGER, 
		officer_state_name VARCHAR(255), 
		dcm_contact_id_purchase_created_by INTEGER, 
		purchase_created_by_name VARCHAR(255), 
		dcm_hierarchiy_id_purchase_created_by INTEGER, 
		purchase_created_by_role VARCHAR(128), 
		officer_sales_office_id INTEGER, 
		officer_sales_office_name VARCHAR(255), 
		officer_sales_office_code VARCHAR(64), 
		officer_sales_unit_id INTEGER, 
		officer_sales_unit_name VARCHAR(255), 
		officer_sales_unit_code VARCHAR(32), 
		officer_taluka_id INTEGER, 
		officer_taluka_name VARCHAR(255), 
		officer_region_id INTEGER, 
		officer_region_name VARCHAR(128), 
		dcm_hierarchies_id_officer_type INTEGER, 
		officer_type_name VARCHAR(128), 
		officer_zlm_state_id INTEGER, 
		officer_zlm_state_name VARCHAR(255), 
		officer_zlm_district_id INTEGER, 
		officer_zlm_district_name VARCHAR(255), 
		officer_external_id VARCHAR(32), 
		officer_name_alt VARCHAR(255), 
		dcm_brands_id INTEGER NOT NULL DEFAULT '0', 
		default_parent_id INTEGER, 
		default_parent_id_extern01 VARCHAR(32), 
		default_parent_name VARCHAR(128), 
		sales_office_id_contractor INTEGER, 
		sales_office_name_contractor VARCHAR(255), 
		sales_office_code_contractor VARCHAR(255), 
		sales_unit_id_contractor INTEGER, 
		sales_unit_name_contractor VARCHAR(255), 
		sales_unit_code_contractor VARCHAR(255), 
		zone_id_contractor INTEGER, 
		zone_name_contractor VARCHAR(255), 
		zcm_state_id_contractor INTEGER, 
		zcm_state_name_contractor VARCHAR(255), 
		zcm_district_id_contractor INTEGER, 
		zcm_district_name_contractor VARCHAR(255), 
		taluka_id_contractor INTEGER, 
		taluka_name_contractor VARCHAR(255), 
		zlm_id_contractor INTEGER, 
		is_deleted_contractor INTEGER, 
		associated_officer_id INTEGER, 
		associated_officer_external_id VARCHAR(30), 
		associated_officer_name VARCHAR(255), 
		associated_officer_mobile_no VARCHAR(30), 
		sale_verifier_officer_external_id VARCHAR(30), 
		sale_verifier_officer_name VARCHAR(255), 
		sale_verifier_officer_mobile_no VARCHAR(30)
	)ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE utf8mb4_0900_ai_ci
	"""

schema = """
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

schema = """
	CREATE TABLE contractors_master (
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