TOOLS = {}

def register_tool(name, description):
    def decorator(func):
        TOOLS[name] = {
            "description": description,
            "func": func
        }
        return func
    return decorator