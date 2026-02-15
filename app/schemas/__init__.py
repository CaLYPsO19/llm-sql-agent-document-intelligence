from .purchase_report import purchase_report_schema
from .balance_sheet import balance_sheet_schema
from .enrollment_report import enrollment_report_schema
from .brands import brand_schema

FULL_SCHEMA = purchase_report_schema + "\n\n" + balance_sheet_schema + "\n\n" + enrollment_report_schema + "\n\n" + brand_schema

