import re
from app.utils.tool_registry import register_tool
from app.services.document.gpt4_vision_service import extract_dl_with_gpt4

DL_REGEXES = [
    # r"^[A-Z]{2}[0-9]{2}[0-9]{4}[0-9]{7}$",
    r"^[A-Z]{2}[0-9]{2}[0-9]{4}[0-9]{6,7}$"
    r"^[A-Z]{2}-[0-9]{2}-[0-9]{4}[0-9]{7}$",
    r"^[A-Z]{2}[0-9]{2}[0-9]{11}$",
    r"^[A-Z]{2}[-/][0-9]{10,11}$"
]
def normalize_dl_number(dl: str) -> str:
    if not dl:
        return ""
    dl = dl.upper().strip()
    dl = dl.replace("–", "-").replace("—", "-")
    dl = dl.replace(" ", "")
    return dl


def is_valid_driving_license(dl: str) -> bool:
    if not dl:
        return False
    dl = dl.strip().upper()
    return any(re.fullmatch(pattern, dl) for pattern in DL_REGEXES)

@register_tool(
    name="dl_gpt4_agent",
    description="Extract DL fields"
)
def dl_gpt4_agent(context):
    result = extract_dl_with_gpt4(context.image_path)
    print("Result---->", result)

    if not result:
        print("BBBBBBBBBBBBBBBBBBBBBB")
        context.extracted_fields = {}
        return
    
    raw_dl = result.get("license_number")
    print("RAW DL:", repr(raw_dl))

    dl_number = normalize_dl_number(raw_dl)
    print("NORMALIZED DL:", dl_number)

    # dl_number = result.get("license_number")
    # print("RAW DL NUMBER FROM GPT:", repr(dl_number))

    # if not is_valid_driving_license(dl_number):
    #     context.extracted_fields = {}
    #     return
    print("AAAAAAAAAAAA")
    context.extracted_fields = {
        "full_name": result.get("full_name"), #req
        "dob": result.get("date_of_birth"), #req
        "license_number": dl_number, #req
        "validity_end": result.get("validity_end"), #req
        "issuing_authority": result.get("issuing_authority"), #req
        # "father_or_spouse_name": result.get("father_or_spouse_name"),
        # "address": result.get("address"),
        # "state": result.get("state"),
        # "district": result.get("district"),
        # "pin_code": result.get("pin_code"),
        # "gender": result.get("gender"),
        # "blood_group": result.get("blood_group"),
        # "organ_donor": result.get("organ_donor"),
        # "issue_date": result.get("issue_date"),
        # "validity_start": result.get("validity_start"),
        # "vehicle_classes": result.get("vehicle_classes"),
        # "photo_present": result.get("photo_present"),
        # "signature_present": result.get("signature_present"),
        # "qr_data": result.get("qr_data")
    }
    print("Extracted fields---->", context.extracted_fields)

    