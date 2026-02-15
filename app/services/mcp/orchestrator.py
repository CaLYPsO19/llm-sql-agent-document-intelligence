from app.utils.tool_registry import TOOLS

def run_tool(name, context):
    return TOOLS[name]["func"](context)

def run_mcp(context):
    print("======================================")
    run_tool("document_classifier", context)
    print("Document type identified as:", context.document_type)

    if context.document_type == "PAN":
        # run_tool("qna_agent", context)
        run_tool("pan_gpt4_agent", context)
    elif context.document_type == "DRIVING_LICENSE":
        print("DL---------------->")
        run_tool("dl_gpt4_agent", context)
    elif context.document_type == "AADHAAR":
        print("calling aadhar gpt4 agent----------->")
        run_tool("aadhar_gpt4_agent", context)
    else:
        context.extracted_fields = {}

    return context




