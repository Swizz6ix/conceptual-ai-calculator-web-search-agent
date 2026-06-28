def calculator(expression):
    """
    Evaluates a mathematical expression and returns the result.

    Args:
        expression (str): A string containing a mathematical expression.

    Returns:
        float: The result of evaluating the mathematical expression.
    """
    try:
        result = eval(expression)
        return result
    except Exception as e:
        print(f"Error evaluating expression: {e}")
        return None