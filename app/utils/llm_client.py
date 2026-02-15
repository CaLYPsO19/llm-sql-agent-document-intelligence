def call_llm(prompt: str) -> str:
    """
    Temporary stub for LLM calls.
    Replace later with OpenAI / Gemini / Claude.
    """
    prompt_lower = prompt.lower()

    if "database" in prompt_lower or "sql" in prompt_lower:
        return "DATABASE_QUERY"

    if "pan" in prompt_lower:
        return "PAN"

    if "verify" in prompt_lower:
        return "DOCUMENT_VERIFICATION"

    return "UNKNOWN"