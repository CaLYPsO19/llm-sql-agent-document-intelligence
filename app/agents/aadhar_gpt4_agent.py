import re
from app.utils.tool_registry import register_tool
from app.services.document.gpt4_vision_service import extract_aadhar_with_gpt4

def is_valid_aadhar(aadhar: str) -> bool:
    # return bool(re.fullmatch(r"^\d{12}$", aadhar or ""))
    return bool(re.fullmatch(r"^\d{4}\s?\d{4}\s?\d{4}$", aadhar or ""))

# Verhoeff algorithm
d = [
    [0,1,2,3,4,5,6,7,8,9],
    [1,2,3,4,0,6,7,8,9,5],
    [2,3,4,0,1,7,8,9,5,6],
    [3,4,0,1,2,8,9,5,6,7],
    [4,0,1,2,3,9,5,6,7,8],
    [5,9,8,7,6,0,4,3,2,1],
    [6,5,9,8,7,1,0,4,3,2],
    [7,6,5,9,8,2,1,0,4,3],
    [8,7,6,5,9,3,2,1,0,4],
    [9,8,7,6,5,4,3,2,1,0]
]
p = [
    [0,1,2,3,4,5,6,7,8,9],
    [1,5,7,6,2,8,3,0,9,4],
    [5,8,0,3,7,9,6,1,4,2],
    [8,9,1,6,0,4,3,5,2,7],
    [9,4,5,3,1,2,6,8,7,0],
    [4,2,8,6,5,7,3,9,0,1],
    [2,7,9,3,8,0,6,4,1,5],
    [7,0,4,6,9,1,3,2,5,8]
]
inv = [0,4,3,2,1,5,6,7,8,9]

def validate_aadhaar(aadhaar):
    if not aadhaar.isdigit() or len(aadhaar) != 12:
        return False
    c = 0
    for i, num in enumerate(reversed(aadhaar)):
        c = d[c][p[i % 8][int(num)]]
    return c == 0

@register_tool(
    name="aadhar_gpt4_agent",
    description="Extract AADHAR fields"
)
def aadhar_gpt4_agent(context):
    print("-----+++++++++------")
    result = extract_aadhar_with_gpt4(context.image_path)
    print("Result---->", result)

    if not result:
        context.extracted_fields = {}
        return
    
    aadhar_number = result.get("aadhar_number")
    if not is_valid_aadhar(aadhar_number):
        context.extracted_fields = {}
        return
    
    context.extracted_fields = {
        "full_name": result.get("full_name"),
        "guardian_name": result.get("guardian_name"),
        "dob": result.get("date_of_birth"),
        "gender": result.get("gender"),
        "aadhar_number": aadhar_number,
        "address": result.get("address"),
        "mobile_number": result.get("mobile_number")
    }