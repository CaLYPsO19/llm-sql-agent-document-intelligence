# from app.utils.tool_registry import register_tool
# import re

# @register_tool(
#     name="pan_agent",
#     description="Extracts PAN card fields"
# )
# def pan_agent(context):
#     text = context.ocr_text

#     pan = re.search(r"[A-Z]{5}[0-9]{4}[A-Z]", text)
#     context.extracted_fields["pan"] = pan.group() if pan else None




import re
from app.utils.tool_registry import register_tool

@register_tool(
    name="pan_agent",
    description="Extracts PAN card fields"
)
def pan_agent(context):
    text = context.ocr_text

    pan = re.search(r"[A-Z]{5}[0-9]{4}[A-Z]", text)
    dob = re.search(r"\d{2}/\d{2}/\d{4}", text)

    context.extracted_fields = {
        "pan": pan.group() if pan else None,
        "dob": dob.group() if dob else None
    }
