# from app.utils.tool_registry import register_tool
# import base64, os, re
# from openai import OpenAI

# client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# def image_to_base64(image_path):
#     with open(image_path, "rb") as f:
#         return base64.b64encode(f.read()).decode("utf-8")
    
# @register_tool(
#     name="qna_agent",
#     description="answers questions based on document image"
# )
# def qna_agent(context):
#     image_base64 = image_to_base64(context.image_path)

#     response = client.chat.completions.create(
#         model="gpt-4o",
#         messages=[
#             {
#                 "role": "user",
#                 "content": [
#                     {
#                         "type": "text",
#                         "text": (
#                             "You are a question answering system.\n"
#                             "This image is an Indian PAN card.\n\n"
#                             "Answer the following question:\n"
#                             "{question}\n\n"
#                             "Rules:\n"
#                             "- Return ONLY valid JSON\n"
#                             "- Use null if a field is missing\n"
#                             "- Do NOT guess or hallucinate\n"
#                         )
#                     },
#                     {
#                         "type": "image_url",
#                         "image_url": {
#                             "url": f"data:image/jpeg;base64,{image_base64}"
#                         }
#                     }
#                 ]
#             }
#         ],
#         temperature=0
#     )

#     content = response.choices[0].message.content
# =======================================================
from app.utils.tool_registry import register_tool
import re

@register_tool(
    name="qna_agent",
    description='answers questions based on document image'
)
def qna_agent(context):
    result = get_info(ccontext.image_path)

    if not result:
        context.info = {}
        return
    
    pan_number = result.get("pan_number")

