from web_search import web_search
from calculator import calculator
from tool_selection import select_tool as select_tool

def agent(query: str) -> str:
    """
    Main agent function that processes the user's query and selects the appropriate tool
    to handle the request.

    Args:
        query (str): The user's query or request.

    Returns:
        str: The result of the selected tool's operation.
    """
    # Select the appropriate tool based on the query
    selected_tool = select_tool(query)

    if selected_tool == "calculator":
        # Extract the mathematical expression from the query
        expression = query.split(maxsplit=2)[-1].strip()
        result = calculator(expression)
        return f"Result of the calculation: {result}"

    elif selected_tool == "web_search":
        # Perform a web search with the given query
        results = web_search(query)
        return f"Web search results: {results}"

    else:
        return "No suitable tool found for the given query."