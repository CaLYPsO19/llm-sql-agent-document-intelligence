import re
from app.utils.tool_registry import register_tool
from app.services.document.gpt4_vision_service import extract_pan_with_gpt4

def is_valid_pan(pan: str) -> bool:
    return bool(re.fullmatch(r"[A-Z]{5}[0-9]{4}[A-Z]", pan or ""))

@register_tool(
    name="pan_gpt4_agent",
    description="Extract PAN fields"
)
def pan_gpt4_agent(context):
    result = extract_pan_with_gpt4(context.image_path)

    if not result:
        context.extracted_fields = {}
        return

    pan_number = result.get("pan_number")

    if not is_valid_pan(pan_number):
        context.extracted_fields = {}
        return

    context.extracted_fields = {
        "full_name": result.get("full_name"),
        "father_name": result.get("father_name"),
        "dob": result.get("date_of_birth"),
        "pan_number": pan_number
    }
