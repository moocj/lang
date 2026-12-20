def expression_type(node):
    if node["kind"] == "INTEGER":
        return "INTEGER"
    elif node["kind"] == "FLOAT":
        return "FLOAT"
    elif node["kind"] in ["ADD", "SUBTRACT", "MULTIPLY"]:
        left, right = expression_type(node["left"]), expression_type(node["right"])
        if left == "FLOAT" or right == "FLOAT":
            return "FLOAT"
        return "INTEGER"
    elif node["kind"] == "DIVIDE":
        # check both left and right to ensure they are valid types
        left, right = expression_type(node["left"]), expression_type(node["right"])
        return "FLOAT"
    elif node["kind"] == "NEGATE":
        return expression_type(node["operand"])
    else:
        raise ValueError("Type is not recognised")


