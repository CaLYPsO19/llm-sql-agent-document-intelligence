from app.utils.tool_registry import register_tool
from app.utils.llm_client import call_llm

@register_tool(
    name="intent_router",
    description="Decide if input is DB query or document verification"
)
def intent_router(context):
    prompt = f"""
    Classify the user intent:
    {context.user_input}

    Options:
    DATABASE_QUERY
    DOCUMENT_VERIFICATION
    """
    context.intent = call_llm(prompt)