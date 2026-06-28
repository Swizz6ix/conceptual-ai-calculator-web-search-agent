def select_tool(query):
    """
    Selects the most appropriate tool from a list of tools based on the given query.

    Args:
        query (str): The user's query or request.

    Returns:
        str: The name of the selected tool.
    """
    # Placeholder logic for selecting a tool based on the query
    # In a real implementation, this could involve natural language processing,
    # keyword matching, or other heuristics to determine the best tool.

    if any(keyword in query.lower() for keyword in ["calculate", "math", "compute"]):
        return "calculator"
    
    elif any(keyword in query.lower() for keyword in ["search", "find", "lookup"]):
        return "web_search"
    
    else:
        return "unknown_tool"