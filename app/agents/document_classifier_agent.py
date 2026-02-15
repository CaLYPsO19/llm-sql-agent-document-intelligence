# from app.utils.tool_registry import register_tool
# from app.utils.llm_client import call_llm
# @register_tool(
#     name="document_classifier",
#     description="Identifies document type"
# )
# def document_classifier(context):
#     prompt = f"""
#     Identify document type from OCR text:
#     {context.ocr_text}
#     Return only:
#     PAN or UNKNOWN
#     """
#     context.document_type = call_llm(prompt)



# from app.utils.tool_registry import register_tool
# from app.utils.llm_client import call_llm
# @register_tool(
#     name="document_classifier",
#     description="Identifies PAN card from OCR text"
# )
# def document_classifier(context):
#     prompt = f"""
#     Is the following text from an Indian PAN card?
#     Text:
#     {context.ocr_text}
#     Answer only YES or NO.
#     """
#     response = call_llm(prompt)
#     context.document_type = "PAN" if "YES" in response else "UNKNOWN"



# from app.utils.tool_registry import register_tool
# @register_tool(
#     name="document_classifier",
#     description="Identifies PAN card from OCR text"
# )
# def document_classifier(context):
#     print(context.ocr_text)

#     # FORCE SET — no conditions
#     context.document_type = "PAN"





# from app.utils.tool_registry import register_tool

# @register_tool(
#     name="document_classifier",
#     description="Identifies PAN card from OCR text"
# )
# def document_classifier(context):
#     text = (context.ocr_text or "").lower()

#     if (
#         "income tax department" in text
#         or "permanent account number" in text
#         or "govt. of india" in text
#         or "government of india" in text
#     ):
#         context.document_type = "PAN"
#     else:
#         context.document_type = "UNKNOWN"

from app.utils.tool_registry import register_tool
import base64, os, re
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def image_to_base64(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


@register_tool(
    name="document_classifier",
    description="Classify Indian identity documents"
)
def document_classifier(context):
    image_base64 = image_to_base64(context.image_path)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            "Identify the document type from this image.\n"
                            "Choose exactly one:\n"
                            "- PAN\n"
                            "- AADHAAR\n"
                            "- PASSPORT\n"
                            "- DRIVING_LICENSE\n"
                            "- VOTER_ID\n"
                            "-RATION_CARD\n"
                            "- OTHER\n\n"
                            "Return ONLY the document type word."
                        )
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    }
                ]
            }
        ],
        temperature=0
    )

    doc_type = response.choices[0].message.content.strip().upper()
    context.document_type = doc_type



