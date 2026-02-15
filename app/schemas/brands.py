brand_schema = """
CREATE TABLE dcm_brands (
    id INT NOT NULL AUTO_INCREMENT,

    name VARCHAR(255) COLLATE latin1_swedish_ci NOT NULL,
    dcm_organization_id INT NOT NULL,

    is_active ENUM('1', '0') COLLATE latin1_swedish_ci DEFAULT NULL,

    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    brand_logo VARCHAR(222) COLLATE latin1_swedish_ci DEFAULT NULL,
    external_code VARCHAR(32) COLLATE latin1_swedish_ci DEFAULT NULL,

    PRIMARY KEY (id),

    INDEX idx_dcm_organization_id (dcm_organization_id),
    INDEX idx_external_code (external_code)

) ENGINE=InnoDB
DEFAULT CHARSET=latin1
COLLATE=latin1_swedish_ci;
"""
